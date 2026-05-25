from bs4 import BeautifulSoup

with open("food-hygiene-exam/moex_results_robust.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "html.parser")

start_year = soup.find("select", {"id": "ctl00_holderContent_wUctlExamYearStart_ddlExamYear"})
if start_year:
    selected = start_year.find("option", selected=True)
    print("Start Year Selected:", selected.text.strip() if selected else "None")
    
end_year = soup.find("select", {"id": "ctl00_holderContent_wUctlExamYearEnd_ddlExamYear"})
if end_year:
    selected = end_year.find("option", selected=True)
    print("End Year Selected:", selected.text.strip() if selected else "None")

category = soup.find("input", {"id": "ctl00_holderContent_txtCategoryName"})
if category:
    print("Category Value:", category.get("value"))
    
# Let's count row length
table = soup.find("table", {"id": "ctl00_holderContent_tblExamQand"})
if table:
    rows = table.find_all("tr")
    print("Total rows:", len(rows))
