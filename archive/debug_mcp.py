import requests
import sys

headers = {
    "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg",
    "Accept": "text/event-stream"
}
url = "https://api.twinkleai.tw/mcp/"

print(f"Sending GET to {url} with Accept: text/event-stream...", flush=True)
try:
    response = requests.get(url, headers=headers, stream=True, timeout=10)
    print("Response Status Code:", response.status_code, flush=True)
    print("Response Headers:", response.headers, flush=True)
    print("Reading first few lines of the stream...", flush=True)
    count = 0
    for line in response.iter_lines():
        if line:
            print(f"Stream: {line.decode('utf-8')}", flush=True)
            count += 1
            if count > 5:
                break
except Exception as e:
    print("Error:", e, flush=True)
