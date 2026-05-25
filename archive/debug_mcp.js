const url = "https://api.twinkleai.tw/mcp/";
const headers = {
  "Authorization": "Bearer sk-8Fm18FoV19Mkanc1l46oYg",
  "Accept": "text/event-stream",
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
};

console.log("Connecting to " + url + "...");
fetch(url, { headers })
  .then(async res => {
    console.log("Status:", res.status);
    console.log("Headers:", Object.fromEntries(res.headers.entries()));
    if (!res.body) {
      console.log("No body in response");
      return;
    }
    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    console.log("Waiting for data...");
    // Set a timeout to abort if we don't get data in 10s
    const timer = setTimeout(() => {
      console.log("Timeout! No data received in 10s. Closing...");
      process.exit(0);
    }, 10000);

    while (true) {
      const { done, value } = await reader.read();
      if (done) {
        console.log("Stream done");
        break;
      }
      clearTimeout(timer);
      console.log("Received chunk:\n", decoder.decode(value));
      break; // Exit after first chunk
    }
    process.exit(0);
  })
  .catch(err => {
    console.error("Error:", err);
    process.exit(1);
  });
