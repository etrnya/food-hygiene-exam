from playwright.sync_api import sync_playwright

def main():
    print("Starting Playwright...", flush=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        print("Navigating to MOEX search page...", flush=True)
        # Ignore SSL errors
        page.goto("https://wwwq.moex.gov.tw/exam/wFrmExamQandASearch.aspx", wait_until="networkidle", timeout=30000)
        print("Page loaded. Title:", page.title(), flush=True)
        page.screenshot(path="food-hygiene-exam/moex_playwright_initial.png")
        print("Screenshot saved to food-hygiene-exam/moex_playwright_initial.png", flush=True)
        browser.close()

if __name__ == "__main__":
    main()
