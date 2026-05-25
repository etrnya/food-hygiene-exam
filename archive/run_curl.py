import subprocess
import sys

cmd = [
    "curl",
    "-v",
    "-N",
    "-4",
    "-H", "Authorization: Bearer sk-invalidkey",
    "-H", "Accept: text/event-stream",
    "https://api.twinkleai.tw/mcp/"
]

print("Running command with INVALID key:", " ".join(cmd), flush=True)
try:
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    print("STDOUT:")
    print(result.stdout)
    print("STDERR:")
    print(result.stderr)
except subprocess.TimeoutExpired as e:
    print("Timeout expired!")
    print("STDOUT SO FAR:")
    print(e.stdout if e.stdout else "")
    print("STDERR SO FAR:")
    print(e.stderr if e.stderr else "")
except Exception as e:
    print("Error:", e)
