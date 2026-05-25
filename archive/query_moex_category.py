from playwright.sync_api import sync_playwright
import time

def main():
    print("Starting Playwright...", flush=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        print("Navigating to MOEX search page...", flush=True)
        page.goto("https://wwwq.moex.gov.tw/exam/wFrmExamQandASearch.aspx", wait_until="networkidle", timeout=30000)
        
        print("Clicking '切換至進階查詢'...", flush=True)
        page.click("#ctl00_holderContent_ibtnFull")
        page.wait_for_load_state("networkidle")
        
        # Fill in Year Range: 101 to 115 (2012 to 2026)
        print("Setting Year Range (2012 to 2026)...", flush=True)
        page.select_option("#ctl00_holderContent_wUctlExamYearStart_ddlExamYear", value="2012")
        page.select_option("#ctl00_holderContent_wUctlExamYearEnd_ddlExamYear", value="2026")
        
        # Fill in Category (類科): 食品衛生檢驗
        print("Filling in Category (類科): 食品衛生檢驗...", flush=True)
        page.fill("#ctl00_holderContent_txtCategoryName", "食品衛生檢驗")
        
        # Click Query Button
        print("Clicking Query...", flush=True)
        page.click("#ctl00_holderContent_btnQuery")
        
        # Wait for the results to load
        print("Waiting for results...", flush=True)
        # The results table is #ctl00_holderContent_tblExamQand
        try:
            page.wait_for_selector("#ctl00_holderContent_tblExamQand tr", timeout=20000)
            print("Results loaded successfully!", flush=True)
        except Exception as e:
            print("Timeout waiting for results or no results found.", flush=True)
            
        page.screenshot(path="food-hygiene-exam/moex_results_screenshot.png")
        print("Screenshot saved.", flush=True)
        
        # Save page HTML
        html = page.content()
        with open("food-hygiene-exam/moex_results.html", "w", encoding="utf-8") as f:
            f.write(html)
        print("Saved HTML to food-hygiene-exam/moex_results.html", flush=True)
        
        browser.close()

if __name__ == "__main__":
    main()
