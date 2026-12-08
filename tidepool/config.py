import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def inbox_dir():
    return os.environ.get("TIDEPOOL_INBOX", os.path.join(ROOT, "data", "inbox"))


def profile_path():
    return os.environ.get("TIDEPOOL_PROFILE", os.path.join(ROOT, "data", "profile.json"))


def brief_path():
    return os.environ.get("TIDEPOOL_BRIEF", os.path.join(ROOT, "var", "brief.json"))


def port(default):
    return int(os.environ.get("PORT", str(default)))
