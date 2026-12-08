from tidepool.config import port
from tidepool.httputil import serve
from tidepool.stages import attach_summaries


def main():
    def health(_payload):
        return {"ok": True}

    def run(payload):
        return {"brief": attach_summaries(payload.get("ranked") or [])}

    serve({("GET", "/health"): health, ("POST", "/summarize"): run}, port(8303))


if __name__ == "__main__":
    main()
