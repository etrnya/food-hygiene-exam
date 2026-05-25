import httpx
from httpx_sse import connect_sse
import sys

headers = {
    "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg",
    "Accept": "text/event-stream"
}
url = "https://api.twinkleai.tw/mcp/"

print(f"Connecting to SSE stream at {url}...", flush=True)
try:
    with httpx.Client(timeout=15.0) as client:
        with connect_sse(client, "GET", url, headers=headers) as event_stream:
            print("Connected! Waiting for events...", flush=True)
            for event in event_stream.iter_sse():
                print(f"Event: {event.event}, Data: {event.data}", flush=True)
                # Break after the first event to avoid hanging
                break
except Exception as e:
    print("Error:", e, flush=True)
