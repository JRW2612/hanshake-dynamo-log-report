There is an Apache-style access log at `/app/access.log`.

Parse the log and write a JSON summary report to `/app/report.json` with exactly
these three fields:

- `total_requests` (integer) — the total number of request lines in the log.
- `unique_ips` (integer) — the number of distinct client IP addresses.
- `top_path` (string) — the request path that appears most often (e.g. `/index.html`).

The report should contain only these fields, for example (illustrative values,
not the actual answer):

```json
{"total_requests": 42, "unique_ips": 7, "top_path": "/home"}
```
