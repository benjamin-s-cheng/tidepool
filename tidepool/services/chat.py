from tidepool.config import port
from tidepool.httputil import serve
from tidepool.pipeline import ask


def main():
    def health(_payload):
        return {"ok": True}

    def question(payload):
        return ask(payload.get("question", ""))

    serve({("GET", "/health"): health, ("POST", "/ask"): question}, port(8304))


if __name__ == "__main__":
    main()
