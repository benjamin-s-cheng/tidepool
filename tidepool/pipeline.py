import json
import os

from tidepool.config import brief_path, inbox_dir, profile_path
from tidepool.stages import attach_summaries, chat_reply, load_inbox, rank_items


def load_profile(path=None):
    with open(path or profile_path(), "r", encoding="utf-8") as handle:
        return json.load(handle)


def build(today=None, folder=None, profile=None):
    items = load_inbox(folder or inbox_dir())
    profile = profile if profile is not None else load_profile()
    ranked = rank_items(items, profile.get("interests", []), today=today)
    return attach_summaries(ranked)


def save_brief(brief, path=None):
    path = path or brief_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(brief, handle, indent=2)
    return path


def load_brief(path=None):
    path = path or brief_path()
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def ask(question, brief=None):
    if brief is None:
        brief = load_brief()
    return chat_reply(question, brief)
