import json

with open("food-hygiene-exam/parsed_exams.json", "r", encoding="utf-8") as f:
    exams = json.load(f)
    
prof_exams = [e for e in exams if e["is_professional"]]
print("Total exams parsed:", len(exams))
print("Total professional exams:", len(prof_exams))

# Let's count by subject
subjects_count = {}
for e in prof_exams:
    subj = e["subject"]
    subjects_count[subj] = subjects_count.get(subj, 0) + 1
    
print("\nProfessional subjects count:")
for subj, count in sorted(subjects_count.items(), key=lambda x: x[1], reverse=True):
    print(f"  {subj}: {count}")
