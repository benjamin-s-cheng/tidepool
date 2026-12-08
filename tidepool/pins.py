"""Pins sit at the top. Muted tags drop out before ranking matters."""

import os
import sqlite3
import threading
import time


def without_tags(items, muted):
    blocked = {tag.lower() for tag in muted}
    kept = []
    for item in items:
        tags = {tag.lower() for tag in item.get("tags") or []}
        if tags & blocked:
            continue
        kept.append(item)
    return kept


def apply_pins(items, pinned_ids):
    pinned = []
    rest = []
    wanted = list(pinned_ids)
    by_id = {item.get("id"): item for item in items}
    for item_id in wanted:
        if item_id in by_id:
            pinned.append(by_id[item_id])
    pinned_set = {item.get("id") for item in pinned}
    for item in items:
        if item.get("id") not in pinned_set:
            rest.append(item)
    return pinned + rest


class PinBook:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pins (
                item_id TEXT PRIMARY KEY,
                created_at REAL NOT NULL
            )
            """
        )
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS mutes (
                tag TEXT PRIMARY KEY,
                created_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def pin(self, item_id, created_at=None):
        now = time.time() if created_at is None else created_at
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO pins (item_id, created_at) VALUES (?, ?) ON CONFLICT(item_id) DO NOTHING",
                    (item_id, now),
                )

    def mute(self, tag, created_at=None):
        now = time.time() if created_at is None else created_at
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO mutes (tag, created_at) VALUES (?, ?) ON CONFLICT(tag) DO NOTHING",
                    (tag.lower(), now),
                )

    def pinned_ids(self):
        with self._lock:
            rows = self.conn.execute("SELECT item_id FROM pins ORDER BY created_at, item_id").fetchall()
        return [row[0] for row in rows]

    def muted_tags(self):
        with self._lock:
            rows = self.conn.execute("SELECT tag FROM mutes ORDER BY tag").fetchall()
        return [row[0] for row in rows]

    def close(self):
        self.conn.close()


def shape(items, book):
    filtered = without_tags(items, book.muted_tags())
    return apply_pins(filtered, book.pinned_ids())
