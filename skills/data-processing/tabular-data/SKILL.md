---
name: tabular-data
description: Transform, validate, and summarize CSV, JSON, JSONL, and YAML tables without loading entire files into chat. Use when converting formats, filtering rows, joining on a key, checking schemas, or profiling messy spreadsheets. Also trigger on pandas/csv/json cleanup, duplicate detection, or "what's in this file".
license: MIT
metadata:
  category: data-processing
  tags: csv,json,yaml,etl
---

# Tabular Data

Prefer a short script over pasting 10k rows into the model. Chat is for the question and the summary; files are for the data.

## Default approach

1. **Sample first** — header + a few rows (`head`, `wc -l`, a 20-row read). Infer delimiter, encoding, and types from the sample.
2. **State the schema** — column names, types, uniqueness, nulls, the join key if any.
3. **Transform with a script** — Python stdlib (`csv`, `json`, `pathlib`) unless the repo already uses pandas/polars. Write output next to the source with a clear suffix (`.clean.csv`, `.jsonl`).
4. **Validate** — row counts in vs out, required columns present, key uniqueness if claimed.
5. **Report** — row/column counts, rejects, and a 3-row preview. Do not dump the dataset.

## Gotchas

- Excel CSVs: try `utf-8-sig` then `latin-1`; do not silently drop characters
- Numbers as identifiers (`00123`, phone, ZIP) stay strings
- Dates stay ISO-8601 in outputs unless the user named a locale format
- JSONL ≠ pretty JSON array. Preserve line-delimited shape when the source is logs
- Never "fix" PII by printing it. Aggregate or hash if the user is debugging presence, not values
- In-place overwrite only with an explicit backup or when the user demanded it

## Output contract

```text
rows_in, rows_out, rows_dropped
columns: ...
warnings: (duplicate keys, mixed types, empty file)
preview: first 3 output rows
path: ...
```

If a transform is ambiguous (which date column, which join type), pick a default, state it, and make it easy to rerun.
