"""Json clippings sit next to markdown. The collector only reads markdown today."""

import json
import os


def clipping_from_json(payload, source_id):
    tags = payload.get("tags") or []
    if isinstance(tags, str):
        tags = [part.strip() for part in tags.split(",") if part.strip()]
    return {
        "id": source_id,
        "title": payload.get("title") or source_id,
        "date": payload.get("date") or "1970-01-01",
        "tags": tags,
        "body": (payload.get("body") or "").strip(),
    }


def load_json_inbox(folder):
    items = []
    if not os.path.isdir(folder):
        return items
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".json"):
            continue
        path = os.path.join(folder, name)
        with open(path, "r", encoding="utf-8") as handle:
            payload = json.load(handle)
        if isinstance(payload, list):
            for index, row in enumerate(payload):
                items.append(clipping_from_json(row, "%s#%d" % (name, index)))
        else:
            items.append(clipping_from_json(payload, name))
    return items


def merge_inboxes(markdown_items, json_items):
    return list(markdown_items) + list(json_items)
