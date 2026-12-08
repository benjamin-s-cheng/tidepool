"""A flat export of whatever the brief currently is."""

import csv
import io


COLUMNS = ("id", "title", "date", "score", "tags")


def to_csv(items):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(COLUMNS), lineterminator="\n")
    writer.writeheader()
    for item in items:
        writer.writerow(
            {
                "id": item.get("id") or "",
                "title": item.get("title") or "",
                "date": item.get("date") or "",
                "score": item.get("score") if item.get("score") is not None else "",
                "tags": ",".join(item.get("tags") or []),
            }
        )
    return buffer.getvalue()


def from_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    rows = []
    for row in reader:
        score = row.get("score") or ""
        tags = [part for part in (row.get("tags") or "").split(",") if part]
        rows.append(
            {
                "id": row.get("id") or "",
                "title": row.get("title") or "",
                "date": row.get("date") or "",
                "score": float(score) if score else None,
                "tags": tags,
            }
        )
    return rows
