const { Client } = require("@modelcontextprotocol/sdk/client/index.js");
const { SSEClientTransport } = require("@modelcontextprotocol/sdk/client/sse.js");

const transport = new SSEClientTransport(new URL("https://api.twinkleai.tw/mcp/"), {
  eventSourceInitDict: {
    headers: {
      "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg",
      "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
  }
});

const client = new Client({
  name: "antigravity-client",
  version: "1.0.0"
}, {
  capabilities: {}
});

async function run() {
  console.log("Connecting via official JS SDK with User-Agent override...");
  
  // Set a timeout of 15s
  const timeoutTimer = setTimeout(() => {
    console.error("Connection timed out after 15s!");
    process.exit(1);
  }, 15000);

  await client.connect(transport);
  clearTimeout(timeoutTimer);
  
  console.log("Connected successfully!");
  console.log("Listing tools...");
  
  const tools = await client.listTools();
  console.log("\n--- Tools Found ---");
  console.log(JSON.stringify(tools, null, 2));
  
  process.exit(0);
}

run().catch(err => {
  console.error("Error running client:", err);
  process.exit(1);
});
