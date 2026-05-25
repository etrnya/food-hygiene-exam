import json
import os

def main():
    json_path = "food-hygiene-exam/categorized_questions.json"
    js_path = "food-hygiene-exam/questions_db.js"
    
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found!")
        return
        
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    # Write as a global JS variable
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("// Auto-generated question database for the Study Portal\n")
        f.write("window.QUESTIONS_DB = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";\n")
        
    print(f"Successfully wrote question database to {js_path}")

if __name__ == "__main__":
    main()
