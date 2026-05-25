import asyncio
import json
from mcp import ClientSession
from mcp.client.sse import sse_client

async def main():
    headers = {
        "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg"
    }
    url = "https://api.twinkleai.tw/mcp/"
    print(f"Connecting to {url} with headers...")
    try:
        async with sse_client(url, headers=headers) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                print("Initializing session...")
                await session.initialize()
                
                print("Listing tools...")
                tools_result = await session.list_tools()
                print(f"\nFound {len(tools_result.tools)} tools:")
                for tool in tools_result.tools:
                    print(f"\n- {tool.name}: {tool.description}")
                    # Convert inputSchema to a readable string or dict
                    schema = getattr(tool, 'inputSchema', None) or getattr(tool, 'input_schema', None)
                    print(f"  Schema: {json.dumps(schema, indent=2, ensure_ascii=False)}")
                    
    except Exception as e:
        import traceback
        print("Error connecting to MCP server:")
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
