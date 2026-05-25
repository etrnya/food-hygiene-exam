import requests
import json

headers = {
    "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream"
}
url = "https://api.twinkleai.tw/mcp/"

payload = {
    "jsonrpc": "2.0",
    "method": "tools/list",
    "params": {},
    "id": 1
}

print(f"Sending POST to {url} with Accept: application/json, text/event-stream...", flush=True)
try:
    r = requests.post(url, headers=headers, json=payload, timeout=10)
    print("Status:", r.status_code)
    print("Headers:", dict(r.headers))
    print("Content:")
    try:
        print(json.dumps(r.json(), indent=2, ensure_ascii=False))
    except Exception:
        print(r.text[:500])
except Exception as e:
    print("Error:", e)
