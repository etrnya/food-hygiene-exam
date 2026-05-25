import requests

def test_key(key):
    headers = {
        "Authorization": f"Bearer {key}",
    }
    url = "https://api.twinkleai.tw/mcp/"
    try:
        r = requests.get(url, headers=headers, timeout=5)
        print(f"Key: {key}")
        print(f"  Status Code: {r.status_code}")
        print(f"  Content: {r.text[:300]}\n")
    except Exception as e:
        print(f"Key: {key} failed with error: {e}\n")

test_key("sk-8Fm18FoV19Mkanc1l46oYg")
test_key("sk-invalidkey")
