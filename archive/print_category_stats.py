import json
import sys

# Ensure stdout uses UTF-8
sys.stdout.reconfigure(encoding='utf-8')

with open("food-hygiene-exam/categorized_questions.json", "r", encoding="utf-8") as f:
    data = json.load(f)
    
print("Subject and Topic distribution:")
for subj, topics in data.items():
    print(f"\nSubject: {subj}")
    total_subj = sum(len(q) for q in topics.values())
    print(f"  Total Questions: {total_subj}")
    
    # Sort topics by count descending
    for topic, q_list in sorted(topics.items(), key=lambda x: len(x[1]), reverse=True):
        percent = (len(q_list) / total_subj * 100) if total_subj > 0 else 0
        print(f"    - {topic}: {len(q_list)} ({percent:.1f}%)")
