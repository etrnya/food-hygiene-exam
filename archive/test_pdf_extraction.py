import requests
import pypdf
import os
import urllib3
import sys
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Set stdout to UTF-8 to prevent encoding issues when printing to console
sys.stdout.reconfigure(encoding='utf-8')

def main():
    pdf_url = "https://wwwq.moex.gov.tw/exam/wHandExamQandA_File.ashx?t=Q&code=114080&c=265&s=2107&q=1"
    output_pdf = "food-hygiene-exam/test_exam.pdf"
    
    print(f"Downloading from {pdf_url}...")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    r = requests.get(pdf_url, headers=headers, verify=False)
    print("Download Status:", r.status_code)
    print("Content Type:", r.headers.get("Content-Type"))
    
    with open(output_pdf, "wb") as f:
        f.write(r.content)
        
    print(f"Saved PDF to {output_pdf}")
    
    # Try to extract text
    print("Extracting text using pypdf...")
    reader = pypdf.PdfReader(output_pdf)
    num_pages = len(reader.pages)
    print("Number of pages:", num_pages)
    
    full_text = ""
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        print(f"--- Page {i+1} Text Length: {len(text)}")
        full_text += text + "\n"
        
    with open("food-hygiene-exam/test_exam_extracted.txt", "w", encoding="utf-8") as f:
        f.write(full_text)
        
    print("Done! Extracted text saved to food-hygiene-exam/test_exam_extracted.txt")

if __name__ == "__main__":
    main()
