# tidepool layout

```
inbox/*.md
  -> collector
  -> dedupe by normalized title (newer date wins)
  -> ranker (recency + interest tags)
  -> optional weighted taste after "more like this"
  -> summarizer
  -> digest markdown
  -> reading queue (queued, reading, done, skipped)
  -> chat over the saved brief
```

Clusters are just shared tags. I am not embedding the pile. The duplicate retrieval note is in the inbox on purpose so dedupe has something to drop.

Taste weights live next to the profile. A tag that reaches weight 1 gets appended to interests. Downvotes floor at 0.
