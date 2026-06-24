# dynamo/log-report — Fixed Terminal-Bench 2 Task

A Harbor (Terminal-Bench 2) task that asks an agent to parse an Apache access log and emit a JSON summary report.

---

## What this task does

The agent is given `/app/access.log` and must write `/app/report.json` containing:

```json
{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}
```

---

## Repo structure

```
dynamo-log-report/
├── task.toml                  # Harbor task config
├── instruction.md             # Agent-facing instructions
├── access.log                 # Input log file
├── environment/
│   └── Dockerfile             # Pinned base image, no solution leak
├── tests/
│   ├── test.sh                # Runs pytest, writes /reward and /app/ctrf.json
│   └── test_outputs.py        # Verifies exact values in report.json
└── solution/
    ├── solve.sh               # Oracle entrypoint
    └── solve.py               # Oracle implementation
```

---

## Bugs fixed

| Axis | Bug | Fix |
|---|---|---|
| **Format** | `artifacts` was a string `"/app/out.json"` | Changed to array `["/app/report.json"]` |
| **Format** | Wrong artifact filename `out.json` | Corrected to `report.json` |
| **Environment** | `FROM python:latest` unpinned | Pinned to `python:3.12-slim@sha256:...` |
| **Environment** | `solution_hint.py` copied into agent image | Removed from Dockerfile and build context |
| **Environment** | `allow_internet = true` | Changed to `false` (task needs no network) |
| **Verifier** | Only checked file exists and is non-empty | Now checks exact values: `total_requests==6`, `unique_ips==3`, `top_path=="/index.html"` |
| **Verifier** | Reward written to `/app/reward.txt` | Fixed to `/reward` (correct Harbor path) |
| **Verifier** | `ctrf.json` never generated | Added `--json-report --json-report-file=/app/ctrf.json` to pytest call |
| **Instruction** | No output path, no format, no field names | Specifies `/app/report.json`, JSON format, exact field names and definitions |

---

## Running locally

**Oracle run (expect reward=1):**
```bash
python3 solution/solve.py
bash tests/test.sh
cat /reward          # → 1
```

**NOP agent run (expect reward=0):**
```bash
# do not run solve.py
bash tests/test.sh
cat /reward          # → 0
```

**Bugged solution (expect reward=0):**
```python
# In solution/solve.py, replace the json.dump with:
json.dump({"total_requests": 99, "unique_ips": 1, "top_path": "/wrong"}, out)
# Then run tests/test.sh → reward=0
```
