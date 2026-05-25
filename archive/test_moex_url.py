import requests

url = "https://wwwc.moex.gov.tw/main/exam/wFrmExamQandA.aspx"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
try:
    r = requests.get(url, headers=headers, timeout=10)
    with open("food-hygiene-exam/moex_page.html", "w", encoding="utf-8") as f:
        f.write(r.text)
    print("Status:", r.status_code)
    print("Wrote page to food-hygiene-exam/moex_page.html")
except Exception as e:
    print("Error:", e)
