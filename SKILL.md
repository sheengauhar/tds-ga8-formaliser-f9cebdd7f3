# Find the TDS lecture moment

For a student's question about where a topic appears in a TDS video, answer with valid JSON only:

```json
{"question":"the original doubt","links":["https://www.youtube.com/watch?v=VIDEO_ID&t=123s"]}
```

Keep the doubt unchanged. Return at most five different videos, best match first. Use integer seconds. Include no explanation or Markdown outside the JSON.

## Search the transcript index

The public catalog and compact transcript indexes are at:

`https://raw.githubusercontent.com/sheengauhar/tds-ga8-formaliser-f9cebdd7f3/main/`

1. Fetch `q9-catalog.json`. It lists official TDS videos and indicates which have English captions.
2. Choose two to six distinctive words from the doubt, including product names and synonyms. For Google Cloud deployment, try `google`, `cloud`, `gcp`, `deploy`, `deployment`, and `hosting`.
3. Fetch each distinct `q9-index-LETTER.jsonl.gz` shard needed for those words (digits use `q9-index-0-9.jsonl.gz`). Decompress with `gzip -dc` and keep rows whose `w` exactly equals a query word. Each JSON line is `{ "w": "word", "id": "VIDEO_ID", "t": [seconds, ...] }`.
4. Rank IDs where multiple query words occur near one another in time. Use the catalog title as an extra clue. Keep only the best few candidates.
5. For each candidate, fetch `q9-caption-VIDEO_ID.en.vtt.gz`, decompress it, and inspect the lines around the indexed timestamps. Confirm the topic is actually discussed. Set `t` to the first caption timestamp where that discussion begins. A title alone is not evidence. If needed, search more words or candidates.
6. Return only confirmed links, with no more than five unique video IDs. If no transcript supports a match, return an empty `links` array.

Use `curl -fsSL` for HTTPS GETs. Cache downloaded shards and candidate captions under `/tmp` for this doubt. Never download the full caption collection: the indexes are small, and only a few captions are needed. Keep the response strictly valid JSON.
