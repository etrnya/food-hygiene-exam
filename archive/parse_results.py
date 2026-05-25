import sys
from bs4 import BeautifulSoup
import os
import json

def main():
    file_path = "food-hygiene-exam/moex_results.html"
    if not os.path.exists(file_path):
        print(f"File {file_path} not found!")
        return
        
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()
        
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table", {"id": "ctl00_holderContent_tblExamQand"})
    
    if not table:
        print("Table #ctl00_holderContent_tblExamQand not found!")
        return
        
    rows = table.find_all("tr")
    print(f"Total rows in table: {len(rows)}")
    
    output_lines = []
    
    # We will iterate through rows and parse them.
    # Typically, ASP.NET tables have some header/grouping rows.
    # Let's save a structured JSON and a readable text file.
    parsed_items = []
    current_exam_name = ""
    current_category_name = ""
    
    for i, row in enumerate(rows):
        cells = [c.text.strip() for c in row.find_all(["td", "th"])]
        cells_clean = [c for c in cells if c]
        
        # Check if this row represents an exam header (e.g. "101年公務人員高等考試三級考試...")
        # Usually, an exam header row spans across columns or has class like "ULQandA_ExamHeader"
        # Let's check the classes of the tr
        row_classes = row.get("class", [])
        
        # Let's collect links
        links = []
        for a in row.find_all("a", href=True):
            a_text = a.text.strip()
            a_href = a["href"]
            # Complete the URL
            full_url = f"https://wwwq.moex.gov.tw/exam/{a_href}"
            links.append({"text": a_text, "url": full_url})
            
        row_info = {
            "index": i,
            "classes": row_classes,
            "cells": cells_clean,
            "links": links
        }
        parsed_items.append(row_info)
        
        output_lines.append(f"Row {i} (Classes: {row_classes}):")
        output_lines.append(f"  Cells: {cells_clean}")
        if links:
            output_lines.append(f"  Links: {links}")
            
    with open("food-hygiene-exam/parsed_rows.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))
        
    with open("food-hygiene-exam/parsed_rows.json", "w", encoding="utf-8") as f:
        json.dump(parsed_items, f, ensure_ascii=False, indent=2)
        
    print("Saved parsing results to food-hygiene-exam/parsed_rows.txt and parsed_rows.json")

if __name__ == "__main__":
    main()
