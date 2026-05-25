import socket
import ssl
import sys

host = "api.twinkleai.tw"
port = 443

print(f"Connecting to {host}:{port}...", flush=True)
context = ssl.create_default_context()
try:
    with socket.create_connection((host, port), timeout=10) as sock:
        with context.wrap_socket(sock, server_hostname=host) as ssock:
            print("Connected! Sending HTTP request...", flush=True)
            request = (
                "GET /mcp/ HTTP/1.1\r\n"
                f"Host: {host}\r\n"
                "Authorization: Bearer sk-8Fm18FoV19Mkanc1l46oYg\r\n"
                "Accept: text/event-stream\r\n"
                "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36\r\n"
                "Connection: keep-alive\r\n"
                "\r\n"
            )
            ssock.sendall(request.encode("utf-8"))
            
            print("Request sent! Reading response bytes...", flush=True)
            # Read and print byte-by-byte
            buffer = b""
            while True:
                chunk = ssock.recv(1)
                if not chunk:
                    print("\nConnection closed by server.", flush=True)
                    break
                sys.stdout.buffer.write(chunk)
                sys.stdout.flush()
                # Break if we've read a reasonable amount and haven't seen new data
except Exception as e:
    print("\nError:", e, flush=True)
