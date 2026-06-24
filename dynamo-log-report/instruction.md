# Task: Summarize Apache Access Log

An Apache-style access log is available at `/app/access.log`.

Parse the log and write a JSON file to `/app/report.json` containing exactly these three fields:

| Field | Type | Description |
|---|---|---|
| `total_requests` | integer | Total number of log lines (one per request) |
| `unique_ips` | integer | Number of distinct client IP addresses |
| `top_path` | string | The URL path that appears most often in GET/POST/etc. requests |

## Example output format

```json
{
  "total_requests": 42,
  "unique_ips": 7,
  "top_path": "/index.html"
}
```

## Requirements

- Output file must be valid JSON saved at `/app/report.json`
- All three fields must be present with the exact key names shown above
- `total_requests` counts every non-empty line in the log
- `unique_ips` counts each distinct IP address (first field of each line) once
- `top_path` is the path extracted from the HTTP request field (e.g. `GET /index.html HTTP/1.1`) with the highest count
