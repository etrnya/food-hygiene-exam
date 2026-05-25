import json
import os
import asyncio
import httpx
import pypdf
import sys
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Ensure stdout uses UTF-8
sys.stdout.reconfigure(encoding='utf-8')

def sanitize_filename(name):
    return "".join(c for c in name if c.isalnum() or c in (' ', '_', '-', '(' , ')')).strip()

async def download_and_extract(client, sem, idx, total, exam, downloads_dir, texts_dir, failed_exams):
    year = exam["year_roc"]
    level = exam["level"]
    subject = exam["subject"]
    url = exam["links"]["question"]
    
    base_name = f"{year}年_{level}_{subject}"
    safe_name = sanitize_filename(base_name)
    pdf_path = os.path.join(downloads_dir, f"{safe_name}.pdf")
    txt_path = os.path.join(texts_dir, f"{safe_name}.txt")
    
    # Check if already processed
    if os.path.exists(txt_path) and os.path.getsize(txt_path) > 0:
        print(f"[{idx}/{total}] Skipped: {safe_name}", flush=True)
        return
        
    async with sem:
        print(f"[{idx}/{total}] Downloading: {safe_name}...", flush=True)
        
        # Download PDF if not exists
        download_success = True
        if not os.path.exists(pdf_path) or os.path.getsize(pdf_path) == 0:
            try:
                # Add a tiny delay between requests within the worker
                await asyncio.sleep(0.5)
                response = await client.get(url, timeout=20.0)
                if response.status_code == 200 and "application/pdf" in response.headers.get("Content-Type", "").lower():
                    # Write blockingly to disk (small file, okay)
                    with open(pdf_path, "wb") as f:
                        f.write(response.content)
                else:
                    print(f"  [{safe_name}] Failed download: Status {response.status_code}, Content-Type: {response.headers.get('Content-Type')}", flush=True)
                    download_success = False
            except Exception as e:
                print(f"  [{safe_name}] Error downloading: {e}", flush=True)
                download_success = False
                
        if not download_success:
            failed_exams.append((base_name, "Download Failed"))
            return
            
        # Extract text from PDF blockingly (run in executor to keep loop responsive)
        try:
            loop = asyncio.get_running_loop()
            full_text = await loop.run_in_executor(None, extract_pdf_text, pdf_path)
            
            if not full_text.strip():
                print(f"  [{safe_name}] Warning: Extracted text is empty", flush=True)
                failed_exams.append((base_name, "Empty Text / Scanned PDF"))
                with open(txt_path, "w", encoding="utf-8") as f:
                    f.write("[WARNING: Empty text extracted from PDF. Might be a scanned document or require OCR.]\n")
            else:
                with open(txt_path, "w", encoding="utf-8") as f:
                    f.write(full_text)
                print(f"  [{safe_name}] Extracted successfully. ({len(full_text)} chars)", flush=True)
                
        except Exception as e:
            print(f"  [{safe_name}] Error extracting text: {e}", flush=True)
            failed_exams.append((base_name, f"Extraction Failed: {e}"))

def extract_pdf_text(pdf_path):
    reader = pypdf.PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"
    return full_text

async def main():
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
    
    # 5 concurrent downloads
    sem = asyncio.Semaphore(5)
    failed_exams = []
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    # Use httpx with disabled SSL verification
    limits = httpx.Limits(max_keepalive_connections=5, max_connections=10)
    async with httpx.AsyncClient(headers=headers, verify=False, limits=limits) as client:
        tasks = []
        for idx, exam in enumerate(prof_exams, 1):
            tasks.append(
                download_and_extract(client, sem, idx, total_count, exam, downloads_dir, texts_dir, failed_exams)
            )
        await asyncio.gather(*tasks)
        
    print("\n========================================", flush=True)
    print(f"Process complete!", flush=True)
    print(f"Failed: {len(failed_exams)}", flush=True)
    if failed_exams:
        for name, err in failed_exams:
            print(f"  - {name}: {err}", flush=True)

if __name__ == "__main__":
    asyncio.run(main())
