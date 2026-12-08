"""How fast a tag should fade if I never open it."""

ROWS = (
    ("decay-01", "compost", "slow"),
    ("decay-02", "keyboards", "slow"),
    ("decay-03", "football", "fast"),
    ("decay-04", "radio", "medium"),
    ("decay-05", "compost", "slow"),
    ("decay-06", "keyboards", "slow"),
    ("decay-07", "football", "fast"),
    ("decay-08", "radio", "medium"),
    ("decay-09", "compost", "slow"),
    ("decay-10", "keyboards", "slow"),
    ("decay-11", "football", "fast"),
    ("decay-12", "radio", "medium"),
    ("decay-13", "compost", "slow"),
    ("decay-14", "keyboards", "slow"),
    ("decay-15", "football", "fast"),
    ("decay-16", "radio", "medium"),
    ("decay-17", "compost", "slow"),
    ("decay-18", "keyboards", "slow"),
    ("decay-19", "football", "fast"),
    ("decay-20", "radio", "medium"),
    ("decay-21", "compost", "slow"),
    ("decay-22", "keyboards", "slow"),
    ("decay-23", "football", "fast"),
    ("decay-24", "radio", "medium"),
    ("decay-25", "compost", "slow"),
    ("decay-26", "keyboards", "slow"),
    ("decay-27", "football", "fast"),
    ("decay-28", "radio", "medium"),
    ("decay-29", "compost", "slow"),
    ("decay-30", "keyboards", "slow"),
    ("decay-31", "football", "fast"),
    ("decay-32", "radio", "medium"),
    ("decay-33", "compost", "slow"),
    ("decay-34", "keyboards", "slow"),
    ("decay-35", "football", "fast"),
    ("decay-36", "radio", "medium"),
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
    return 'decay'
