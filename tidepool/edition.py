"""Turn the ranked brief into a file I can leave on the desktop."""

import os

from tidepool.library import dedupe, edition_for, render_digest
from tidepool.pipeline import build
from tidepool.stages import load_inbox


def prepare_items(folder):
    return dedupe(load_inbox(folder))


def write_edition(folder, dest, today, hour, profile_interests=None):
    """profile_interests is accepted so a caller can pass a taste-adjusted list later."""
    items = prepare_items(folder)
    # build() reads the inbox itself. Dedupe is applied to the brief titles after.
    brief = build(today=today, folder=folder)
    seen = set()
    cleaned = []
    for item in brief:
        key = item["title"].strip().lower()
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(item)
    edition = edition_for(hour)
    text = render_digest(cleaned, edition=edition)
    folder_out = os.path.dirname(dest)
    if folder_out:
        os.makedirs(folder_out, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(text)
    return {"edition": edition, "count": len(cleaned), "path": dest, "interests": profile_interests}


def top_titles(path, limit=3):
    titles = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line[:2].rstrip(".").isdigit() or (line[:1].isdigit() and line[1:3] == ". "):
                titles.append(line)
            if len(titles) >= limit:
                break
    return titles
