import requests
from bs4 import BeautifulSoup
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://wwwq.moex.gov.tw/exam/wFrmExamQandASearch.aspx"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Origin": "https://wwwq.moex.gov.tw",
    "Referer": url
}

session = requests.Session()
session.verify = False

try:
    print("Step 1: Fetching initial page...")
    r1 = session.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(r1.text, "html.parser")
    
    # Extract ASP.NET variables
    viewstate = soup.find("input", {"id": "__VIEWSTATE"})["value"]
    eventval = soup.find("input", {"id": "__EVENTVALIDATION"})["value"]
    generator = soup.find("input", {"id": "__VIEWSTATEGENERATOR"})["value"]
    
    print("Found VIEWSTATE length:", len(viewstate))
    print("Found EVENTVALIDATION length:", len(eventval))
    
    # Step 2: Post back to switch to advanced search
    data = {
        "__EVENTTARGET": "ctl00$holderContent$ibtnFull",
        "__EVENTARGUMENT": "",
        "__LASTFOCUS": "",
        "__VIEWSTATE": viewstate,
        "__VIEWSTATEGENERATOR": generator,
        "__EVENTVALIDATION": eventval,
        "ctl00$holderContent$wUctlExamYearStart$ddlExamYear": "2026",
        "ctl00$holderContent$wUctlExamYearEnd$ddlExamYear": "2026",
        "ctl00$holderContent$ddlExamCode": "",
        "ctl00$holderContent$ibtnFull": "切換至進階查詢"
    }
    
    print("Step 2: Posting back to switch to advanced search...")
    r2 = session.post(url, headers=headers, data=data, timeout=15)
    print("Response Status:", r2.status_code)
    
    with open("food-hygiene-exam/moex_advanced.html", "w", encoding="utf-8") as f:
        f.write(r2.text)
    print("Wrote response to food-hygiene-exam/moex_advanced.html")
    
except Exception as e:
    print("Error:", e)
