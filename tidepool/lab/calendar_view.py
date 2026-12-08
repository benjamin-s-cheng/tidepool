"""Edition names for days of a small month."""

ROWS = (
    ("calendar-view-01", "morning", "read first"),
    ("calendar-view-02", "afternoon", "skim"),
    ("calendar-view-03", "evening", "leave it"),
    ("calendar-view-04", "morning", "read first"),
    ("calendar-view-05", "afternoon", "skim"),
    ("calendar-view-06", "evening", "leave it"),
    ("calendar-view-07", "morning", "read first"),
    ("calendar-view-08", "afternoon", "skim"),
    ("calendar-view-09", "evening", "leave it"),
    ("calendar-view-10", "morning", "read first"),
    ("calendar-view-11", "afternoon", "skim"),
    ("calendar-view-12", "evening", "leave it"),
    ("calendar-view-13", "morning", "read first"),
    ("calendar-view-14", "afternoon", "skim"),
    ("calendar-view-15", "evening", "leave it"),
    ("calendar-view-16", "morning", "read first"),
    ("calendar-view-17", "afternoon", "skim"),
    ("calendar-view-18", "evening", "leave it"),
    ("calendar-view-19", "morning", "read first"),
    ("calendar-view-20", "afternoon", "skim"),
    ("calendar-view-21", "evening", "leave it"),
    ("calendar-view-22", "morning", "read first"),
    ("calendar-view-23", "afternoon", "skim"),
    ("calendar-view-24", "evening", "leave it"),
    ("calendar-view-25", "morning", "read first"),
    ("calendar-view-26", "afternoon", "skim"),
    ("calendar-view-27", "evening", "leave it"),
    ("calendar-view-28", "morning", "read first"),
    ("calendar-view-29", "afternoon", "skim"),
    ("calendar-view-30", "evening", "leave it"),
    ("calendar-view-31", "morning", "read first"),
    ("calendar-view-32", "afternoon", "skim"),
    ("calendar-view-33", "evening", "leave it"),
    ("calendar-view-34", "morning", "read first"),
    ("calendar-view-35", "afternoon", "skim"),
    ("calendar-view-36", "evening", "leave it"),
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
    return 'calendar-view'
