from tidepool.config import inbox_dir, port
from tidepool.httputil import serve
from tidepool.stages import load_inbox


def main():
    def health(_payload):
        return {"ok": True}

    def collect(_payload):
        return {"items": load_inbox(inbox_dir())}

    serve({("GET", "/health"): health, ("POST", "/collect"): collect}, port(8301))


if __name__ == "__main__":
    main()
