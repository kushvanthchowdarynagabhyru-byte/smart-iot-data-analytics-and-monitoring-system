"""Smart IoT Data Analytics and Monitoring System - run this file."""
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

from analytics import Analyzer
from dashboard import render
from database import Database
from sensors import read_all

INTERVAL = 2          # seconds between readings
PORT = 8000
page = "<meta http-equiv='refresh' content='1'>Starting..."


def monitor():
    """Collect, analyze, store and publish readings forever."""
    global page
    analyzer, database = Analyzer(), Database()
    while True:
        results = [analyzer.analyze(r) for r in read_all()]
        database.save(results)
        for r in results:
            if r["status"] != "OK":
                print(f"{r['status']}: {r['device']} {r['sensor']} = {r['value']} {r['unit']}")
        page = render(results, database.recent_alerts())
        time.sleep(INTERVAL)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = page.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass  # keep the console for alerts only


if __name__ == "__main__":
    Thread(target=monitor, daemon=True).start()
    print(f"Dashboard: http://localhost:{PORT}  (Ctrl+C to stop)")
    try:
        HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
