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
        
        # Select Start Year: 2012 (101年)
        print("Selecting Start Year: 2012...", flush=True)
        page.select_option("#ctl00_holderContent_wUctlExamYearStart_ddlExamYear", value="2012")
        print("Waiting for postback...", flush=True)
        page.wait_for_load_state("networkidle")
        time.sleep(2)  # Extra buffer for ASP.NET update panel
        
        # Select End Year: 2026 (115年)
        print("Selecting End Year: 2026...", flush=True)
        page.select_option("#ctl00_holderContent_wUctlExamYearEnd_ddlExamYear", value="2026")
        print("Waiting for postback...", flush=True)
        page.wait_for_load_state("networkidle")
        time.sleep(2)
        
        # Fill in Category (類科): 食品衛生檢驗
        print("Filling in Category (類科): 食品衛生檢驗...", flush=True)
        page.fill("#ctl00_holderContent_txtCategoryName", "食品衛生檢驗")
        
        # Click Query Button
        print("Clicking Query...", flush=True)
        page.click("#ctl00_holderContent_btnQuery")
        
        # Wait for results
        print("Waiting for results table to load...", flush=True)
        try:
            page.wait_for_selector("#ctl00_holderContent_tblExamQand tr", timeout=25000)
            print("Results loaded!", flush=True)
        except Exception as e:
            print("Timeout or error waiting for results:", e, flush=True)
            
        # Take a screenshot to verify
        page.screenshot(path="food-hygiene-exam/moex_results_screenshot_robust.png")
        print("Screenshot saved to food-hygiene-exam/moex_results_screenshot_robust.png", flush=True)
        
        # Save HTML
        html = page.content()
        with open("food-hygiene-exam/moex_results_robust.html", "w", encoding="utf-8") as f:
            f.write(html)
        print("Saved HTML to food-hygiene-exam/moex_results_robust.html", flush=True)
        
        browser.close()

if __name__ == "__main__":
    main()
