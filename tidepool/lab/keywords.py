"""Keywords I expect to see in a clipping."""

ROWS = (
    ("keywords-01", "compost", "browns and greens"),
    ("keywords-02", "keyboards", "thumb cluster"),
    ("keywords-03", "retrieval", "heading chunks"),
    ("keywords-04", "workshop", "cool shelf"),
    ("keywords-05", "compost", "browns and greens"),
    ("keywords-06", "keyboards", "thumb cluster"),
    ("keywords-07", "retrieval", "heading chunks"),
    ("keywords-08", "workshop", "cool shelf"),
    ("keywords-09", "compost", "browns and greens"),
    ("keywords-10", "keyboards", "thumb cluster"),
    ("keywords-11", "retrieval", "heading chunks"),
    ("keywords-12", "workshop", "cool shelf"),
    ("keywords-13", "compost", "browns and greens"),
    ("keywords-14", "keyboards", "thumb cluster"),
    ("keywords-15", "retrieval", "heading chunks"),
    ("keywords-16", "workshop", "cool shelf"),
    ("keywords-17", "compost", "browns and greens"),
    ("keywords-18", "keyboards", "thumb cluster"),
    ("keywords-19", "retrieval", "heading chunks"),
    ("keywords-20", "workshop", "cool shelf"),
    ("keywords-21", "compost", "browns and greens"),
    ("keywords-22", "keyboards", "thumb cluster"),
    ("keywords-23", "retrieval", "heading chunks"),
    ("keywords-24", "workshop", "cool shelf"),
    ("keywords-25", "compost", "browns and greens"),
    ("keywords-26", "keyboards", "thumb cluster"),
    ("keywords-27", "retrieval", "heading chunks"),
    ("keywords-28", "workshop", "cool shelf"),
    ("keywords-29", "compost", "browns and greens"),
    ("keywords-30", "keyboards", "thumb cluster"),
    ("keywords-31", "retrieval", "heading chunks"),
    ("keywords-32", "workshop", "cool shelf"),
    ("keywords-33", "compost", "browns and greens"),
    ("keywords-34", "keyboards", "thumb cluster"),
    ("keywords-35", "retrieval", "heading chunks"),
    ("keywords-36", "workshop", "cool shelf"),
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
    return 'keywords'
