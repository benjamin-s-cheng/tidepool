import os
import re
from datetime import date, datetime

SENTENCE = re.compile(r"(?<=[.!?])\s+")


def load_clipping(path):
    with open(path, "r", encoding="utf-8") as handle:
        raw = handle.read()
    if "---" not in raw:
        raise ValueError("missing header in %s" % path)
    header, body = raw.split("---", 1)
    meta = {}
    for line in header.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()
    tags = [part.strip() for part in meta.get("tags", "").split(",") if part.strip()]
    return {
        "id": os.path.basename(path),
        "title": meta.get("title") or os.path.basename(path),
        "date": meta.get("date") or "1970-01-01",
        "tags": tags,
        "body": body.strip(),
    }


def load_inbox(folder):
    items = []
    if not os.path.isdir(folder):
        return items
    for name in sorted(os.listdir(folder)):
        if name.endswith(".md"):
            items.append(load_clipping(os.path.join(folder, name)))
    return items


def parse_day(value):
    return datetime.strptime(value, "%Y-%m-%d").date()


def rank_items(items, interests, today=None):
    today = today or date.today()
    wanted = set(item.lower() for item in interests)
    ranked = []
    for item in items:
        age_days = max(0, (today - parse_day(item["date"])).days)
        freshness = max(0.0, 1.0 - (age_days / 60.0))
        tags = set(tag.lower() for tag in item["tags"])
        matched = sorted(tags & wanted)
        score = freshness + (0.45 * len(matched))
        if matched:
            why = "matched %s, %d days old" % (", ".join(matched), age_days)
        else:
            why = "no interest match, %d days old" % age_days
        ranked.append(
            {
                "id": item["id"],
                "title": item["title"],
                "date": item["date"],
                "tags": item["tags"],
                "body": item["body"],
                "score": round(score, 3),
                "why": why,
            }
        )
    ranked.sort(key=lambda row: (row["score"], row["date"]), reverse=True)
    return ranked


def summarize(body):
    parts = [part.strip() for part in SENTENCE.split(body.strip()) if part.strip()]
    if not parts:
        return ""
    return " ".join(parts[:2])


def attach_summaries(ranked):
    out = []
    for item in ranked:
        row = dict(item)
        row["summary"] = summarize(item.get("body", ""))
        out.append(row)
    return out


def chat_reply(question, brief):
    if not brief:
        return {"answer": "The pile is empty. Drop a clipping in the inbox first."}
    top = brief[0]
    lowered = (question or "").lower()
    if "why" in lowered:
        return {
            "answer": "%s. %s" % (top["title"], top["why"]),
            "title": top["title"],
        }
    if "skip" in lowered or "last" in lowered or "ignore" in lowered:
        last = brief[-1]
        return {
            "answer": "Leave %s for later. %s." % (last["title"], last["why"]),
            "title": last["title"],
        }
    others = [item["title"] for item in brief[1:3]]
    extra = ""
    if others:
        extra = " After that: %s." % "; ".join(others)
    return {
        "answer": "Read %s first. %s%s" % (top["title"], top["summary"], extra),
        "title": top["title"],
    }
