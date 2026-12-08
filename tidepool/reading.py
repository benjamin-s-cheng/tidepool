"""How long a clipping takes to read, and a shelf of past editions."""

import os
import sqlite3
import threading
import time

WORD = 200  # words per minute, the number I use for this pile


def words(text):
    return len((text or "").split())


def minutes(text, pace=WORD):
    count = words(text)
    if count <= 0:
        return 0
    return max(1, int(round(count / float(pace))))


def annotate_times(items, pace=WORD):
    rows = []
    for item in items:
        row = dict(item)
        row["words"] = words(item.get("body") or "")
        row["minutes"] = minutes(item.get("body") or "", pace=pace)
        rows.append(row)
    return rows


def total_minutes(items):
    return sum(item.get("minutes") or 0 for item in items)


class EditionShelf:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS editions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                day TEXT NOT NULL,
                edition TEXT NOT NULL,
                body TEXT NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def save(self, day, edition, body, created_at=None):
        now = time.time() if created_at is None else created_at
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO editions (day, edition, body, created_at) VALUES (?, ?, ?, ?)",
                    (day, edition, body, now),
                )

    def latest(self, edition=None):
        with self._lock:
            if edition:
                row = self.conn.execute(
                    "SELECT day, edition, body, created_at FROM editions WHERE edition = ? ORDER BY id DESC LIMIT 1",
                    (edition,),
                ).fetchone()
            else:
                row = self.conn.execute(
                    "SELECT day, edition, body, created_at FROM editions ORDER BY id DESC LIMIT 1"
                ).fetchone()
        if row is None:
            return None
        return {"day": row[0], "edition": row[1], "body": row[2], "created_at": row[3]}

    def close(self):
        self.conn.close()


def series_key(title):
    parts = (title or "").lower().split()
    return " ".join(parts[:3])


def group_series(items):
    groups = {}
    for item in items:
        key = series_key(item.get("title"))
        groups.setdefault(key, []).append(item)
    rows = []
    for key, members in groups.items():
        if len(members) < 2:
            continue
        rows.append({"key": key, "count": len(members), "titles": [member.get("title") for member in members]})
    rows.sort(key=lambda row: row["count"], reverse=True)
    return rows
