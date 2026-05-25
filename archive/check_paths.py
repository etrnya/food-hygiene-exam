import requests

headers = {
    "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg"
}
base_url = "https://api.twinkleai.tw/mcp"

paths = ["/", "/sse", "/tools", "/messages"]

for path in paths:
    url = base_url + path
    print(f"Testing GET {url}...", flush=True)
    try:
        r = requests.get(url, headers=headers, timeout=5)
        print(f"  Status: {r.status_code}")
        print(f"  Headers: {dict(r.headers)}")
        print(f"  Content: {r.text[:200]}\n")
    except Exception as e:
        print(f"  Error: {e}\n")

    print(f"Testing POST {url}...", flush=True)
    try:
        r = requests.post(url, headers=headers, timeout=5)
        print(f"  Status: {r.status_code}")
        print(f"  Headers: {dict(r.headers)}")
        print(f"  Content: {r.text[:200]}\n")
    except Exception as e:
        print(f"  Error: {e}\n")
