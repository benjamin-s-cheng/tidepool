"""Pile maintenance: dedupe, clusters, a reading queue, taste, digest text."""

import os
import re
import sqlite3
import threading
import time

from tidepool.stages import parse_day, summarize

WORD = re.compile(r"[a-z0-9']+")


def normalize_title(title):
    words = WORD.findall((title or "").lower())
    return " ".join(words)


def dedupe(items):
    """Same title, keep the newer date. The football clip got saved twice once."""
    best = {}
    order = []
    for item in items:
        key = normalize_title(item.get("title"))
        if key not in best:
            order.append(key)
            best[key] = item
            continue
        if item.get("date", "") > best[key].get("date", ""):
            best[key] = item
    return [best[key] for key in order]


def clusters(items):
    groups = {}
    for item in items:
        tags = item.get("tags") or ["untagged"]
        for tag in tags:
            groups.setdefault(tag.lower(), []).append(item["title"])
    return [
        {"tag": tag, "count": len(titles), "titles": titles}
        for tag, titles in sorted(groups.items())
    ]


def taste_delta(profile, item, direction=1):
    """direction 1 means more like this. -1 means less. Weights stay non-negative."""
    interests = list(profile.get("interests") or [])
    weights = dict(profile.get("weights") or {})
    for interest in interests:
        weights.setdefault(interest.lower(), 1.0)
    for tag in item.get("tags") or []:
        key = tag.lower()
        weights[key] = max(0.0, weights.get(key, 0.8) + (0.25 * direction))
        if key not in [name.lower() for name in interests] and weights[key] >= 1.0:
            interests.append(tag)
    updated = dict(profile)
    updated["interests"] = interests
    updated["weights"] = {key: round(value, 3) for key, value in weights.items()}
    return updated


def weighted_score(item, profile, today):
    weights = {key.lower(): value for key, value in (profile.get("weights") or {}).items()}
    interests = [name.lower() for name in profile.get("interests") or []]
    for name in interests:
        weights.setdefault(name, 1.0)
    age_days = max(0, (today - parse_day(item["date"])).days)
    freshness = max(0.0, 1.0 - (age_days / 60.0))
    tag_score = 0.0
    matched = []
    for tag in item.get("tags") or []:
        key = tag.lower()
        if key in weights:
            tag_score += 0.45 * weights[key]
            matched.append(key)
    return {
        "score": round(freshness + tag_score, 3),
        "matched": matched,
        "freshness": round(freshness, 3),
    }


class ReadingQueue:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS queue (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                status TEXT NOT NULL,
                added_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def add(self, item_id, title, added_at=None):
        now = time.time() if added_at is None else added_at
        with self._lock:
            with self.conn:
                self.conn.execute(
                    """
                    INSERT INTO queue (id, title, status, added_at) VALUES (?, ?, ?, ?)
                    ON CONFLICT(id) DO UPDATE SET title = excluded.title
                    """,
                    (item_id, title, "queued", now),
                )

    def mark(self, item_id, status):
        if status not in ("queued", "reading", "done", "skipped"):
            raise ValueError("bad status %s" % status)
        with self._lock:
            with self.conn:
                self.conn.execute("UPDATE queue SET status = ? WHERE id = ?", (status, item_id))

    def rows(self, status=None):
        with self._lock:
            if status:
                found = self.conn.execute(
                    "SELECT id, title, status, added_at FROM queue WHERE status = ? ORDER BY added_at",
                    (status,),
                ).fetchall()
            else:
                found = self.conn.execute(
                    "SELECT id, title, status, added_at FROM queue ORDER BY added_at"
                ).fetchall()
        return [dict(row) for row in found]

    def close(self):
        self.conn.close()


def render_digest(brief, edition="morning"):
    lines = ["# %s pile" % edition.capitalize(), ""]
    if not brief:
        lines.append("Nothing queued.")
        return "\n".join(lines)
    for index, item in enumerate(brief, start=1):
        summary = item.get("summary") or summarize(item.get("body") or "")
        lines.append("%d. %s (%.3f)" % (index, item["title"], item.get("score") or 0))
        if item.get("why"):
            lines.append("   %s" % item["why"])
        if summary:
            lines.append("   %s" % summary)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def edition_for(hour):
    if hour < 12:
        return "morning"
    if hour < 18:
        return "afternoon"
    return "evening"
