from bs4 import BeautifulSoup
import os

def main():
    file_path = "food-hygiene-exam/moex_results.html"
    if not os.path.exists(file_path):
        print(f"File {file_path} not found!")
        return
        
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()
        
    soup = BeautifulSoup(html, "html.parser")
    
    # Check if there are other tables or links with "Page" or "Page$"
    # Usually ASP.NET uses pagination links that look like `__doPostBack('ctl00$holderContent$GridView1','Page$2')`
    postback_links = []
    for a in soup.find_all("a", href=True):
        href = a["href"]
        text = a.text.strip()
        if "Page$" in href or "ctl00$holderContent" in href:
            postback_links.append((text, href))
            
    print(f"Found postback links: {len(postback_links)}")
    for link in postback_links[:30]:
        print(f"Text: '{link[0]}' | Href: '{link[1]}'")
        
    # Let's check if there is a next page button or paginator in the table
    # Sometimes it's a gridview pager row at the bottom
    pager = soup.find(class_="pager")
    if pager:
        print("Found class='pager'!")
    else:
        # Check if there is a row containing numbers like 1, 2, 3... at the bottom of the table
        table = soup.find("table", {"id": "ctl00_holderContent_tblExamQand"})
        if table:
            last_rows = table.find_all("tr")[-3:]
            for i, r in enumerate(last_rows):
                print(f"Last row {len(table.find_all('tr'))-3+i}: {[c.text.strip() for c in r.find_all(['td', 'th'])]}")

if __name__ == "__main__":
    main()
