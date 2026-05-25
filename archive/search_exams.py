import asyncio
import httpx
from urllib.parse import urljoin
import json
import sys
import traceback

async def main():
    headers = {
        "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg",
        "Accept": "text/event-stream",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    url = "https://api.twinkleai.tw/mcp/"
    
    print(f"1. Establishing SSE connection to {url}...", flush=True)
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            async with client.stream("GET", url, headers=headers) as response:
                print(f"Response Status: {response.status_code}", flush=True)
                print(f"Response Headers: {dict(response.headers)}", flush=True)
                
                if response.status_code != 200:
                    body = await response.aread()
                    print(f"Error Body: {body.decode()}", flush=True)
                    return
                    
                print("Listening for SSE events...", flush=True)
                event_type = None
                event_data = None
                
                async for line in response.iter_lines():
                    line = line.strip()
                    if not line:
                        if event_type and event_data:
                            print(f"Received Event: {event_type} -> {event_data}", flush=True)
                            if event_type == "endpoint":
                                endpoint_url = urljoin(url, event_data)
                                print(f"Target POST endpoint: {endpoint_url}", flush=True)
                                await run_session(client, endpoint_url)
                                return
                            event_type = None
                            event_data = None
                        continue
                        
                    if line.startswith("event:"):
                        event_type = line[6:].strip()
                    elif line.startswith("data:"):
                        event_data = line[5:].strip()
    except Exception as e:
        print("Exception occurred:", flush=True)
        traceback.print_exc()

async def run_session(client, endpoint_url):
    headers = {
        "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    # 1. Initialize Handshake
    init_payload = {
        "jsonrpc": "2.0",
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {
                "name": "antigravity-custom",
                "version": "1.0.0"
            }
        },
        "id": 1
    }
    
    print("\n2. Sending initialize payload...", flush=True)
    r = await client.post(endpoint_url, headers=headers, json=init_payload)
    print(f"Initialize Response Status: {r.status_code}", flush=True)
    print(f"Initialize Response: {r.text}", flush=True)
    
    # 2. Notify initialized
    notify_payload = {
        "jsonrpc": "2.0",
        "method": "notifications/initialized"
    }
    await client.post(endpoint_url, headers=headers, json=notify_payload)
    
    # 3. List tools
    list_payload = {
        "jsonrpc": "2.0",
        "method": "tools/list",
        "params": {},
        "id": 2
    }
    print("\n3. Listing tools...", flush=True)
    r = await client.post(endpoint_url, headers=headers, json=list_payload)
    print(f"List response status: {r.status_code}", flush=True)
    try:
        tools_data = r.json()
        print("Tools data parsed successfully.", flush=True)
        tools = tools_data.get("result", {}).get("tools", [])
        print(f"Found {len(tools)} tools.", flush=True)
        exam_tool_name = None
        for t in tools:
            name = t.get("name", "")
            desc = t.get("description", "")
            print(f"  - {name}: {desc}", flush=True)
            if "exam" in name or "national" in name:
                exam_tool_name = name
                
        # 4. Run Search
        if exam_tool_name:
            print(f"\n4. Calling exam search tool '{exam_tool_name}' for '食品衛生檢驗'...", flush=True)
            search_payload = {
                "jsonrpc": "2.0",
                "method": "tools/call",
                "params": {
                    "name": exam_tool_name,
                    "arguments": {
                        "query": "食品衛生檢驗"
                    }
                },
                "id": 3
            }
            r_search = await client.post(endpoint_url, headers=headers, json=search_payload)
            print(f"Search Response Status: {r_search.status_code}", flush=True)
            print("Search Results:", flush=True)
            print(r_search.text, flush=True)
            
            # Save results to a file
            with open("food-hygiene-exam/search_results.json", "w", encoding="utf-8") as f:
                f.write(r_search.text)
            print("\nSaved search results to food-hygiene-exam/search_results.json", flush=True)
        else:
            print("\nNo national exam tool found in tool list.", flush=True)
            
    except Exception as e:
        print(f"Failed to parse or list tools: {e}", flush=True)
        print(r.text, flush=True)

if __name__ == "__main__":
    asyncio.run(main())
