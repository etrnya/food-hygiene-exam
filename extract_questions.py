import json
import os
import re
import sys

# Ensure stdout uses UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# Regular expression to match Taiwanese main question numbers: 一、, 二、, 三、, 四、, 五、, 六、, 七、, 八、, 九、, 十、
# Often, there are some spaces or typos, so let's make it robust
MAIN_QUEST_PATTERN = re.compile(r'^([一二三四五六七八九十百]+、)')

def parse_questions_from_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    questions = []
    current_q_num = None
    current_q_text = []
    
    # We want to skip the header lines. The header lines are usually before the first "一、"
    first_q_found = False
    
    for line in lines:
        line_stripped = line.strip()
        if not line_stripped:
            continue
            
        # Check if line starts with a main question number
        match = MAIN_QUEST_PATTERN.match(line_stripped)
        if match:
            first_q_found = True
            # If we were already collecting a question, save it
            if current_q_num and current_q_text:
                questions.append({
                    "number": current_q_num,
                    "text": "\n".join(current_q_text).strip()
                })
            current_q_num = match.group(1)
            current_q_text = [line_stripped]
        else:
            if first_q_found:
                current_q_text.append(line_stripped)
                
    # Save the last question
    if current_q_num and current_q_text:
        questions.append({
            "number": current_q_num,
            "text": "\n".join(current_q_text).strip()
        })
        
    return questions

def main():
    texts_dir = "food-hygiene-exam/extracted_texts"
    if not os.path.exists(texts_dir):
        print(f"Error: {texts_dir} not found!")
        return
        
    files = [f for f in os.listdir(texts_dir) if f.endswith(".txt")]
    print(f"Found {len(files)} text files to parse.")
    
    all_questions = []
    
    for fname in files:
        # Parse metadata from filename: e.g. "112年_高考三級_食品安全與衛生法規.txt"
        parts = fname.replace(".txt", "").split("_")
        if len(parts) < 3:
            continue
        year = parts[0]
        level = parts[1]
        subject = parts[2]
        
        file_path = os.path.join(texts_dir, fname)
        try:
            questions = parse_questions_from_file(file_path)
            for q in questions:
                all_questions.append({
                    "year": year,
                    "level": level,
                    "subject": subject,
                    "number": q["number"],
                    "text": q["text"],
                    "source": fname
                })
        except Exception as e:
            print(f"Error parsing {fname}: {e}")
            
    print(f"Total questions parsed: {len(all_questions)}")
    
    # Save to JSON
    output_path = "food-hygiene-exam/all_questions.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
    print(f"Saved all questions to {output_path}")

if __name__ == "__main__":
    main()
