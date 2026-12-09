# tidepool

A morning pile. I drop clippings in `data/inbox`, a pipeline ranks them against `data/profile.json`, and a small chat answers "what should I read" from the brief it just wrote. Nothing is fetched from the network. If I want a link in the pile I paste it in as a file.

```
collector :8301   reads inbox
ranker    :8302   recency + tag overlap
summarizer:8303   first two sentences
chat      :8304   follow-up questions
gateway   :8300   runs the pipeline, then chats
```

```powershell
python -m tidepool.cli build
python -m tidepool.cli ask "what should I read"
python -m tidepool.cli ask "why that one"
```

```powershell
python scripts/up.py
```

Python 3.10+, standard library only. Dedupe, taste weights, the reading queue, and the edition file are described in `docs/architecture.md`.

## Framework modules

A FastAPI app lives in `framework_app` next to the stdlib services. Run it with `uvicorn framework_app.main:app` after installing `requirements.txt`. Each router validates a command, applies the refusal policy, and keeps rows in memory.
