import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://wwwq.moex.gov.tw/exam/wFrmExamQandASearch.aspx"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
try:
    r = requests.get(url, headers=headers, verify=False, timeout=10)
    with open("food-hygiene-exam/moex_search.html", "w", encoding="utf-8") as f:
        f.write(r.text)
    print("Status:", r.status_code)
    print("Length:", len(r.text))
    print("Wrote page to food-hygiene-exam/moex_search.html")
except Exception as e:
    print("Error:", e)
