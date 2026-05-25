import json
import re
from bs4 import BeautifulSoup

def clean_text(text):
    return re.sub(r'\s+', ' ', text.strip())

def parse_year(text):
    # Match ROC year (e.g. 101 or 112)
    match = re.search(r'(\d+)年', text)
    if match:
        roc_year = int(match.group(1))
        ad_year = roc_year + 1911
        return roc_year, ad_year
    return None, None

def main():
    html_path = "food-hygiene-exam/moex_results_robust.html"
    with open(html_path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
        
    table = soup.find("table", {"id": "ctl00_holderContent_tblExamQand"})
    if not table:
        print("Results table not found!")
        return
        
    rows = table.find_all("tr")
    print(f"Total rows to parse: {len(rows)}")
    
    exams_data = []
    
    current_exam_year_roc = None
    current_exam_year_ad = None
    current_exam_full_name = ""
    current_level = ""  # 高考三級 or 普通考試
    
    # We want to identify professional subjects
    professional_subjects = {
        "高考三級": [
            "食品安全與衛生法規",
            "食品化學",
            "食品加工學",
            "食品微生物學",
            "食品分析與檢驗",
            "生物統計學"
        ],
        "普通考試": [
            "食品安全與衛生法規概要",
            "食品分析與檢驗概要",
            "食品化學概要",
            "食品微生物學概要"
        ]
    }
    
    for row in rows:
        cells = [clean_text(c.text) for c in row.find_all(["td", "th"])]
        if not cells:
            continue
            
        row_text = cells[0]
        
        # Check if it is an Exam Header
        # Examples:
        # "101年公務人員高等考試三級考試暨普通考試"
        # "102年特種考試地方政府公務人員考試"
        if "公務人員高等考試" in row_text or "普通考試" in row_text or "特種考試" in row_text or "公務人員初等考試" in row_text:
            # Parse year
            roc, ad = parse_year(row_text)
            if roc is not None:
                current_exam_year_roc = roc
                current_exam_year_ad = ad
                # Clean up name (remove "本考試所有測驗題標準答案" etc.)
                clean_name = re.sub(r'本考試.*$', '', row_text).strip()
                current_exam_full_name = clean_name
                print(f"Exam Header: {current_exam_full_name} ({ad} AD)")
            continue
            
        # Check if it is a Level/Category header
        # Examples: "高考三級_食品衛生檢驗", "普通考試_食品衛生檢驗", "地方特考三等_食品衛生檢驗"
        if "_食品衛生檢驗" in row_text:
            current_level = row_text.split("_")[0].strip()
            print(f"  Level Group: {current_level}")
            continue
            
        # If it's a subject row, parse the subject name and links
        # Examples: "生物統計學試題", "食品安全與衛生法規概要試題"
        # Wait, the row typically has links inside it
        links = row.find_all("a", href=True)
        if not links:
            continue
            
        # Extract the base subject name (e.g. "生物統計學" from "生物統計學試題" or "生物統計學試題試題")
        subject_name = row_text
        subject_name = re.sub(r'(試題|答案|更正答案)+$', '', subject_name).strip()
        # Some rows might have duplicated texts like "生物統計學試題試題", let's clean it up
        subject_name = re.sub(r'試題.*$', '', subject_name).strip()
        
        # Determine if it's a professional subject
        is_prof = False
        level_key = "高考三級" if "高考" in current_level or "三等" in current_level else "普通考試"
        if level_key in professional_subjects:
            for prof_sub in professional_subjects[level_key]:
                if prof_sub == subject_name or prof_sub + "概要" == subject_name:
                    is_prof = True
                    break
                    
        # Extract links
        pdf_links = {}
        for a in links:
            a_text = clean_text(a.text)
            a_href = a["href"]
            full_url = f"https://wwwq.moex.gov.tw/exam/{a_href}"
            
            if "試題" in a_text:
                pdf_links["question"] = full_url
            elif "更正答案" in a_text:
                pdf_links["corrected_answer"] = full_url
            elif "答案" in a_text:
                pdf_links["answer"] = full_url
                
        # Only add if we have a question link
        if "question" in pdf_links:
            # Avoid duplicate items (sometimes the HTML renders a row twice or has duplicate rows due to styling/tables)
            exam_item = {
                "year_roc": current_exam_year_roc,
                "year_ad": current_exam_year_ad,
                "exam_name": current_exam_full_name,
                "level": current_level,
                "subject": subject_name,
                "is_professional": is_prof,
                "links": pdf_links
            }
            # Deduplicate by (year, exam, level, subject)
            key = (current_exam_year_roc, current_exam_full_name, current_level, subject_name)
            if not any(item["year_roc"] == current_exam_year_roc and 
                       item["exam_name"] == current_exam_full_name and 
                       item["level"] == current_level and 
                       item["subject"] == subject_name for item in exams_data):
                exams_data.append(exam_item)

    print(f"Successfully parsed {len(exams_data)} unique exam items.")
    
    # Save to JSON
    with open("food-hygiene-exam/parsed_exams.json", "w", encoding="utf-8") as f:
        json.dump(exams_data, f, ensure_ascii=False, indent=2)
        
    # Generate Markdown Summary Table
    md_lines = [
        "# 食品衛生檢驗 歷屆國考題庫總表 (2012 - 2026)",
        f"本表共收錄了 **{len(exams_data)}** 筆題目。其中篩選出專業科目以進行分科整理。",
        "",
        "| 年度 | 考試名稱 | 等級 | 科目 | 專業科目 | 試題下載 | 答案下載 |",
        "| --- | --- | --- | --- | --- | --- | --- |"
    ]
    
    for item in sorted(exams_data, key=lambda x: (x["year_roc"] or 0, x["level"], x["subject"]), reverse=True):
        year_str = f"{item['year_roc']}年 ({item['year_ad']})"
        prof_str = "⭐ 專業科目" if item["is_professional"] else "共同科目"
        q_link = f"[📥 試題]({item['links']['question']})"
        
        a_link = ""
        if "corrected_answer" in item["links"]:
            a_link = f"[🔑 更正答案]({item['links']['corrected_answer']})"
        elif "answer" in item["links"]:
            a_link = f"[🔑 答案]({item['links']['answer']})"
        else:
            a_link = "無"
            
        md_lines.append(
            f"| {year_str} | {item['exam_name']} | {item['level']} | {item['subject']} | {prof_str} | {q_link} | {a_link} |"
        )
        
    with open("food-hygiene-exam/parsed_exams_summary.md", "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
        
    print("Wrote summary to food-hygiene-exam/parsed_exams_summary.md")

if __name__ == "__main__":
    main()
