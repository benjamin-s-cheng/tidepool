from tidepool.config import port
from tidepool.httputil import serve
from tidepool.pipeline import load_profile
from tidepool.stages import rank_items


def main():
    def health(_payload):
        return {"ok": True}

    def rank(payload):
        interests = payload.get("interests")
        if interests is None:
            interests = load_profile().get("interests", [])
        return {"ranked": rank_items(payload.get("items") or [], interests)}

    serve({("GET", "/health"): health, ("POST", "/rank"): rank}, port(8302))


if __name__ == "__main__":
    main()
