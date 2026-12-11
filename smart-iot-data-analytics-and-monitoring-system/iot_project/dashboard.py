"""Builds the HTML dashboard page."""
from html import escape

COLORS = {"OK": "#d8f3dc", "WARNING": "#ffe8a1", "CRITICAL": "#ffb3b3"}


def table(headings, rows):
    head = "".join(f"<th>{h}</th>" for h in headings)
    body = ""
    for status, cells in rows:
        body += (f"<tr style='background:{COLORS[status]}'>"
                 + "".join(f"<td>{escape(str(c))}</td>" for c in cells) + "</tr>")
    return f"<table><tr>{head}</tr>{body}</table>"


def render(results, alerts):
    live = [(r["status"], [r["device"], r["sensor"], f"{r['value']} {r['unit']}",
                           r["average"], r["trend"], r["status"]]) for r in results]
    past = [(a[4], a) for a in alerts]
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><meta http-equiv="refresh" content="2">
<title>IoT Monitor</title>
<style>
body {{ font-family: sans-serif; margin: 20px; background: #fff; color: #222; }}
table {{ border-collapse: collapse; margin-bottom: 20px; }}
th, td {{ border: 1px solid #aaa; padding: 6px 12px; }}
</style></head><body>
<h1>Smart IoT Monitoring Dashboard</h1>
<h2>Live readings</h2>
{table(["Device", "Sensor", "Value", "Average", "Trend", "Status"], live)}
<h2>Recent alerts</h2>
{table(["Time", "Device", "Sensor", "Value", "Status"], past) if past else "<p>No alerts yet.</p>"}
</body></html>"""
