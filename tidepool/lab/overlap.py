"""Clippings that share a topic word."""

ROWS = (
    ("overlap-01", "retrieval", "duplicate title"),
    ("overlap-02", "compost", "shade bin"),
    ("overlap-03", "keyboard", "meetup"),
    ("overlap-04", "radio", "thursday net"),
    ("overlap-05", "retrieval", "duplicate title"),
    ("overlap-06", "compost", "shade bin"),
    ("overlap-07", "keyboard", "meetup"),
    ("overlap-08", "radio", "thursday net"),
    ("overlap-09", "retrieval", "duplicate title"),
    ("overlap-10", "compost", "shade bin"),
    ("overlap-11", "keyboard", "meetup"),
    ("overlap-12", "radio", "thursday net"),
    ("overlap-13", "retrieval", "duplicate title"),
    ("overlap-14", "compost", "shade bin"),
    ("overlap-15", "keyboard", "meetup"),
    ("overlap-16", "radio", "thursday net"),
    ("overlap-17", "retrieval", "duplicate title"),
    ("overlap-18", "compost", "shade bin"),
    ("overlap-19", "keyboard", "meetup"),
    ("overlap-20", "radio", "thursday net"),
    ("overlap-21", "retrieval", "duplicate title"),
    ("overlap-22", "compost", "shade bin"),
    ("overlap-23", "keyboard", "meetup"),
    ("overlap-24", "radio", "thursday net"),
    ("overlap-25", "retrieval", "duplicate title"),
    ("overlap-26", "compost", "shade bin"),
    ("overlap-27", "keyboard", "meetup"),
    ("overlap-28", "radio", "thursday net"),
    ("overlap-29", "retrieval", "duplicate title"),
    ("overlap-30", "compost", "shade bin"),
    ("overlap-31", "keyboard", "meetup"),
    ("overlap-32", "radio", "thursday net"),
    ("overlap-33", "retrieval", "duplicate title"),
    ("overlap-34", "compost", "shade bin"),
    ("overlap-35", "keyboard", "meetup"),
    ("overlap-36", "radio", "thursday net"),
)

def find(query):
    wanted = (query or "").strip().lower()
    if not wanted:
        return []
    hits = []
    for left, right, note in ROWS:
        blob = "%s %s %s" % (left, right, note)
        if wanted in blob.lower():
            hits.append({"left": left, "right": right, "note": note})
    return hits


def exact(left):
    for row in ROWS:
        if row[0] == left:
            return {"left": row[0], "right": row[1], "note": row[2]}
    return None


def notes_for(right):
    return [row[2] for row in ROWS if row[1] == right]


def unique_rights():
    seen = []
    for _left, right, _note in ROWS:
        if right not in seen:
            seen.append(right)
    return seen


def unique_lefts():
    return [row[0] for row in ROWS]


def describe():
    lines = []
    for left, right, note in ROWS:
        lines.append("%s -> %s (%s)" % (left, right, note))
    return "\n".join(lines)


def count_right(right):
    return sum(1 for row in ROWS if row[1] == right)


def summary():
    return {
        "rows": len(ROWS),
        "rights": len(unique_rights()),
        "lefts": len(unique_lefts()),
    }


def first(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    return list(ROWS[:n])


def missing(names):
    have = set(unique_lefts())
    return [name for name in names if name not in have]


def overlap(other_lefts):
    have = set(unique_lefts())
    wanted = set(other_lefts)
    return sorted(have & wanted)


def module_name():
    return 'overlap'
