"""Opens the Print-Shop File Rescue interface in a browser.

On Windows, double-click START.bat. Anywhere else: python app.py
Press Ctrl+C in this window to stop it.

It only listens on this computer (127.0.0.1). Nothing is sent to the internet.
"""
import json
import os
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import tool

PORT = 8000             # if it is busy, the next few numbers are tried
MAX_BODY = 10_000


class Server(ThreadingHTTPServer):
    # On Windows, "reuse" would let two copies share one port, so turn it off.
    allow_reuse_address = os.name != "nt"


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, body, kind="application/json"):
        body = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def is_local(self):
        """Refuse requests that reached us through another site's address."""
        port = self.server.server_port
        return self.headers.get("Host") in (f"127.0.0.1:{port}", f"localhost:{port}")

    def do_GET(self):
        if not self.is_local() or self.path != "/":
            return self.reply(404, "Not found", "text/plain")
        self.reply(200, tool.build_page(live=True), "text/html")

    def do_POST(self):
        """Save one new file entry, sent by the Record tab."""
        json_sent = self.headers.get("Content-Type", "").startswith("application/json")
        if not self.is_local() or self.path != "/add" or not json_sent:
            return self.reply(404, "Not found", "text/plain")
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= MAX_BODY:
                raise ValueError
            entry = json.loads(self.rfile.read(size))
            if not isinstance(entry, dict):
                raise ValueError
        except ValueError:
            return self.reply(400, json.dumps({"error": "could not read the form"}))
        try:
            error = tool.add_row(tool.DATA_FILE, entry)
        except OSError:
            error = "data.csv is open in another program. Close it and try again."
        if error:
            return self.reply(400, json.dumps({"error": error}))
        self.reply(200, json.dumps(tool.page_data(*tool.load_rows(tool.DATA_FILE))))

    def log_message(self, *args):
        pass    # keep the window quiet


def start_server():
    for port in range(PORT, PORT + 10):
        try:
            return Server(("127.0.0.1", port), Handler)
        except OSError:
            continue
    sys.exit("Could not start. Close other copies of this tool and try again.")


def open_browser(address):
    if os.name == "nt":     # Edge is on every Windows PC
        try:
            return os.startfile("microsoft-edge:" + address)
        except OSError:
            pass
    webbrowser.open(address)


def main():
    server = start_server()
    address = f"http://127.0.0.1:{server.server_port}/"
    print(f"The tool is running. If no page opened, go to: {address}")
    print("Keep this window open. Close it to stop the tool.", flush=True)
    open_browser(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()
