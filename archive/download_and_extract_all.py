import json
import os
import requests
import pypdf
import time
import sys
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Ensure stdout uses UTF-8
sys.stdout.reconfigure(encoding='utf-8')

def sanitize_filename(name):
    # Remove invalid filename characters
    return "".join(c for c in name if c.isalnum() or c in (' ', '_', '-', '(' , ')')).strip()

def main():
    json_path = "food-hygiene-exam/parsed_exams.json"
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found! Run parse_moex_exams.py first.")
        return
        
    with open(json_path, "r", encoding="utf-8") as f:
        exams = json.load(f)
        
    prof_exams = [e for e in exams if e["is_professional"]]
    total_count = len(prof_exams)
    print(f"Found {total_count} professional exam items in total.", flush=True)
    
    downloads_dir = "food-hygiene-exam/downloads"
    texts_dir = "food-hygiene-exam/extracted_texts"
    os.makedirs(downloads_dir, exist_ok=True)
    os.makedirs(texts_dir, exist_ok=True)
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    success_count = 0
    skipped_count = 0
    failed_exams = []
    
    for idx, exam in enumerate(prof_exams, 1):
        year = exam["year_roc"]
        level = exam["level"]
        subject = exam["subject"]
        url = exam["links"]["question"]
        
        # Construct clean filename
        # e.g., "112年_高考三級_食品安全與衛生法規"
        base_name = f"{year}年_{level}_{subject}"
        safe_name = sanitize_filename(base_name)
        pdf_path = os.path.join(downloads_dir, f"{safe_name}.pdf")
        txt_path = os.path.join(texts_dir, f"{safe_name}.txt")
        
        # Check if already processed
        if os.path.exists(txt_path) and os.path.getsize(txt_path) > 0:
            print(f"[{idx}/{total_count}] Skipped (already extracted): {safe_name}", flush=True)
            skipped_count += 1
            success_count += 1
            continue
            
        print(f"[{idx}/{total_count}] Processing: {safe_name}...", flush=True)
        
        # Download PDF if not exists
        download_success = True
        if not os.path.exists(pdf_path) or os.path.getsize(pdf_path) == 0:
            try:
                # Add a small delay between requests
                time.sleep(1.0)
                r = requests.get(url, headers=headers, verify=False, timeout=20)
                if r.status_code == 200 and r.headers.get("Content-Type", "").lower() == "application/pdf":
                    with open(pdf_path, "wb") as f:
                        f.write(r.content)
                    print(f"  Downloaded PDF successfully.", flush=True)
                else:
                    print(f"  Failed download: Status {r.status_code}, Content-Type: {r.headers.get('Content-Type')}", flush=True)
                    download_success = False
            except Exception as e:
                print(f"  Error downloading: {e}", flush=True)
                download_success = False
                
        if not download_success:
            failed_exams.append((base_name, "Download Failed"))
            continue
            
        # Extract text from PDF
        try:
            reader = pypdf.PdfReader(pdf_path)
            full_text = ""
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    full_text += text + "\n"
                    
            if not full_text.strip():
                print(f"  Warning: Extracted text is empty (scanned image PDF?)", flush=True)
                # Keep a placeholder or log it
                failed_exams.append((base_name, "Empty Text / Scanned PDF"))
                # Write empty anyway to mark progress, or write warning
                with open(txt_path, "w", encoding="utf-8") as f:
                    f.write("[WARNING: Empty text extracted from PDF. Might be a scanned document or require OCR.]\n")
            else:
                with open(txt_path, "w", encoding="utf-8") as f:
                    f.write(full_text)
                print(f"  Extracted text saved. ({len(full_text)} chars)", flush=True)
                success_count += 1
                
        except Exception as e:
            print(f"  Error extracting text: {e}", flush=True)
            failed_exams.append((base_name, f"Extraction Failed: {e}"))
            
    print("\n========================================", flush=True)
    print(f"Process complete!", flush=True)
    print(f"Total Professional Exams: {total_count}", flush=True)
    print(f"Successfully processed: {success_count}", flush=True)
    print(f"Skipped: {skipped_count}", flush=True)
    print(f"Failed: {len(failed_exams)}", flush=True)
    
    if failed_exams:
        print("\nFailed Exams details:", flush=True)
        for name, err in failed_exams:
            print(f"  - {name}: {err}", flush=True)
            
    # Save a run summary
    summary = {
        "total": total_count,
        "success": success_count,
        "skipped": skipped_count,
        "failed_count": len(failed_exams),
        "failed_details": failed_exams
    }
    with open("food-hygiene-exam/processing_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
