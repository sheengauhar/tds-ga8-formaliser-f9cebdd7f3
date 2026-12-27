# Find the TDS lecture moment (efficient, persistent workspace)

Finish in at most 6 shell commands. Combine the fetches in each step into
the single command shown. Every command contains its complete URL; run each
command exactly as written in a fresh shell. Shell variables do not persist
between commands, but files in the current working directory do: use only
the relative paths shown below and never absolute `/tmp/...` paths. Before
using a previously downloaded file, check it exists (`test -f <file>`); if
it is missing, re-download only that one file once and continue — do not
restart the whole workflow.

## Workflow

1. Choose 2 to 4 distinctive single words from the question (product names
   first, then topic words, plus obvious synonyms). Lowercase them. Use
   single words, not phrases.

2. Fetch the catalog once and only the index shards for your words'
   first letters (digits use `q9-index-0-9.jsonl.gz`). Replace `d c g`
   with exactly your words' first letters — no others:

```bash
curl -fsSL https://raw.githubusercontent.com/sheengauhar/tds-ga8-formaliser-f9cebdd7f3/main/q9-catalog.json -o q9-catalog.json && for L in d c g; do curl -fsSL https://raw.githubusercontent.com/sheengauhar/tds-ga8-formaliser-f9cebdd7f3/main/q9-index-$L.jsonl.gz -o q9-index-$L.jsonl.gz; done
```

3. Search the fetched shards for your exact terms in one command. Replace
   the word list and shard filenames with your terms and the shards you
   fetched in step 2. Each row is
   `{"w":"word","id":"VIDEO_ID","t":[seconds,...]}`:

```bash
for f in q9-index-d.jsonl.gz q9-index-c.jsonl.gz q9-index-g.jsonl.gz; do echo "== $f"; gzip -dc $f | grep -E '"w":"(datasette|deploy|cloud)"' | head -20; done
```

4. Pick the strongest candidate: the exact 11-character ID whose rows match
   the most of your terms with timestamps close together. Copy that ID
   exactly from the index output. Then, in one command, confirm it in the
   catalog and fetch its English caption and grep the topic in it. Replace
   `<ID>` with the copied ID and the pattern with your topic words:

```bash
grep -o '"id":"<ID>"[^}]*}' q9-catalog.json && curl -fsSL https://raw.githubusercontent.com/sheengauhar/tds-ga8-formaliser-f9cebdd7f3/main/q9-caption-<ID>.en.vtt.gz | gzip -dc > cap.vtt && grep -n -i -E 'cloud|deploy' cap.vtt | head -20
```

Confirm the catalog line contains `"caption":true`. If the caption does
not discuss the topic, try exactly one alternative candidate (the
second-strongest ID from step 3): repeat step 4 once for that ID, then
stop and return the best supported result or an empty links list.

5. Extract the timestamp of the cue containing your match in one command
   (replace the pattern with the topic phrase you matched in step 4).
   It prints the cue start line, e.g. `00:13:14.960 --> 00:13:20.160`:

```bash
head -n "$(grep -n -i -m1 'cloud run service' cap.vtt | cut -d: -f1)" cap.vtt | grep ' --> ' | tail -1
```

Convert `HH:MM:SS.mmm` to integer seconds (`hours*3600 + minutes*60 +
seconds`, floor).

6. Return the JSON immediately. No further research after step 5:

```json
{"question":"the original question exactly as given","links":["https://www.youtube.com/watch?v=<id-from-step-4>&t=<seconds-from-step-5>s"]}
```

Replace the angle-bracket parts with the real ID and integer seconds.
Never output the template itself or the literal text `VIDEO_ID`. At most
5 links; in practice return the one confirmed link. If no caption supports
a match, return `"links":[]`.

## Stopping rules (mandatory)

- Never repeat a successful catalog fetch.
- Never re-download an already retrieved shard within the same workflow.
- Do not search unrelated video captions once a strong candidate exists.
- Do not perform a full shard sweep merely to reconfirm an identified
  candidate.
- Do not inspect multiple videos when one caption already provides
  sufficient evidence.
- Once the topic is confirmed in the caption, stop all research and
  return JSON immediately.
- Do not continue searching for a theoretically better answer after
  sufficient evidence has been found.
- If the first candidate's caption does not support the topic, try one
  alternative candidate, then return the best supported result or an
  honest empty result. Never explore indefinitely.
- Aim to finish within 6 shell commands total.

## Never do these

- Never invent a video ID, URL, filename, or path.
- Never use absolute `/tmp/...` paths; use only the relative paths above.
- Never use placeholder IDs such as `VIDEO_ID`.
- Never claim a result without checking that video's English caption.
- Never stop after a failed command without trying to correct it once
  (check the URL, shard letter, exact ID); then continue the workflow.
- Never reply with prose or Markdown fences. The final reply is strict
  JSON only, with the original question preserved exactly.
