import sys

from tidepool.pipeline import ask, build, save_brief


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print("usage: python -m tidepool.cli build | ask <question>")
        return 0
    if argv[0] == "build":
        brief = build()
        save_brief(brief)
        for item in brief:
            print("%.3f  %s" % (item["score"], item["title"]))
        return 0
    if argv[0] == "ask":
        question = " ".join(argv[1:]).strip() or "what should I read"
        print(ask(question)["answer"])
        return 0
    print("unknown command", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
