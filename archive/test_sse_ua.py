import httpx
from httpx_sse import connect_sse
import sys

headers = {
    "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg",
    "Accept": "text/event-stream",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
url = "https://api.twinkleai.tw/mcp/"

print(f"Connecting with browser User-Agent to {url}...", flush=True)
try:
    with httpx.Client(timeout=15.0) as client:
        with connect_sse(client, "GET", url, headers=headers) as event_stream:
            print("Connected! Waiting for events...", flush=True)
            for event in event_stream.iter_sse():
                print(f"Event: {event.event}, Data: {event.data}", flush=True)
                break
except Exception as e:
    print("Error:", e, flush=True)
