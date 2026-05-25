from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

def main():
    print("Starting Playwright...", flush=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        print("Navigating to MOEX search page...", flush=True)
        page.goto("https://wwwq.moex.gov.tw/exam/wFrmExamQandASearch.aspx", wait_until="networkidle", timeout=30000)
        
        print("Clicking '切換至進階查詢'...", flush=True)
        # We can click either btnFull or ibtnFull
        page.click("#ctl00_holderContent_ibtnFull")
        page.wait_for_load_state("networkidle")
        
        # Take a screenshot of the advanced search page
        page.screenshot(path="food-hygiene-exam/moex_advanced_page.png")
        print("Advanced search page loaded. Screenshot saved.", flush=True)
        
        html = page.content()
        soup = BeautifulSoup(html, "html.parser")
        
        # Print all input/select fields inside the query block
        query_block = soup.find(class_="query-block")
        if query_block:
            print("Found query block fields:", flush=True)
            for form_elem in query_block.find_all(["input", "select"]):
                elem_id = form_elem.get("id")
                elem_name = form_elem.get("name")
                elem_type = form_elem.get("type", form_elem.name)
                # Find associated label
                label_text = ""
                if elem_id:
                    label = soup.find("label", {"for": elem_id})
                    if label:
                        label_text = label.text.strip()
                print(f"Label: '{label_text}' | ID: '{elem_id}' | Name: '{elem_name}' | Type: '{elem_type}'", flush=True)
        else:
            print("Query block not found in advanced page!", flush=True)
            
        browser.close()

if __name__ == "__main__":
    main()
