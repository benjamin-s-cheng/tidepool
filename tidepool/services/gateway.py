import os

from tidepool.config import port
from tidepool.httputil import get_json, post_json, serve
from tidepool.pipeline import load_profile, save_brief

COLLECTOR = os.environ.get("COLLECTOR_URL", "http://127.0.0.1:8301")
RANKER = os.environ.get("RANKER_URL", "http://127.0.0.1:8302")
SUMMARIZER = os.environ.get("SUMMARIZER_URL", "http://127.0.0.1:8303")
CHAT = os.environ.get("CHAT_URL", "http://127.0.0.1:8304")


def main():
    def health(_payload):
        parts = {}
        for name, base in (
            ("collector", COLLECTOR),
            ("ranker", RANKER),
            ("summarizer", SUMMARIZER),
            ("chat", CHAT),
        ):
            try:
                parts[name] = get_json(base + "/health", timeout=2)
            except Exception as exc:
                parts[name] = {"ok": False, "error": str(exc)}
        return {"ok": all(item.get("ok") for item in parts.values()), "parts": parts}

    def build(_payload):
        collected = post_json(COLLECTOR + "/collect", {})
        profile = load_profile()
        ranked = post_json(
            RANKER + "/rank",
            {"items": collected.get("items", []), "interests": profile.get("interests", [])},
        )
        brief = post_json(SUMMARIZER + "/summarize", {"ranked": ranked.get("ranked", [])})
        save_brief(brief.get("brief", []))
        return {"count": len(brief.get("brief", [])), "top": (brief.get("brief") or [{}])[0].get("title")}

    def question(payload):
        return post_json(CHAT + "/ask", {"question": payload.get("question", "")})

    serve(
        {
            ("GET", "/health"): health,
            ("POST", "/build"): build,
            ("POST", "/ask"): question,
        },
        port(8300),
    )


if __name__ == "__main__":
    main()
