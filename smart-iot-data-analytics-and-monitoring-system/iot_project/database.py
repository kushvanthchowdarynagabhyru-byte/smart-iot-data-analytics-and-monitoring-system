"""SQLite storage."""
import sqlite3
from datetime import datetime


class Database:
    def __init__(self, path="iot_data.db"):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS readings "
                        "(time TEXT, device TEXT, sensor TEXT, value REAL, status TEXT)")

    def save(self, results):
        now = datetime.now().isoformat(timespec="seconds")
        with self.db:
            self.db.executemany(
                "INSERT INTO readings VALUES (?, ?, ?, ?, ?)",
                [(now, r["device"], r["sensor"], r["value"], r["status"]) for r in results])

    def recent_alerts(self, limit=10):
        return self.db.execute(
            "SELECT time, device, sensor, value, status FROM readings "
            "WHERE status != 'OK' ORDER BY rowid DESC LIMIT ?", (limit,)).fetchall()
