# Fresher Job Feed

A small Python service that cleans a job feed and serves a fresher-only search API.
All data in `data/jobs.json` is fictional.

**Live URL:** [_add your Render link here, or write "not deployed"_](https://job-feed-o8mm.onrender.com/jobs?city=Pune&q=analyst)
(Free tier: the first request after idle can take about a minute.)

## What it does
- `jobfeed/feed.py` cleans the posts (city aliases, case, duplicates), keeps roles that accept 0-1 years, and provides `search(jobs, city=None, role_contains=None, fresher_only=True)`, sorted newest first.
- `jobfeed/api.py` serves it over HTTP with FastAPI.

## Run it
```bash
pip install -r requirements-dev.txt
pytest -q                                  # 17 tests
uvicorn jobfeed.api:app --reload           # then open http://127.0.0.1:8000/docs
```

## API
`GET /jobs?city=Pune&q=analyst` returns a JSON list, newest first.

| Param | Meaning | Default |
|---|---|---|
| `city` | City name; aliases work (`bangalore` = `Bengaluru`) | all cities |
| `q` | Case-insensitive match on the job title | no filter |
| `fresher_only` | `false` to include experienced roles | `true` |

`GET /health` returns `{"status": "ok", "jobs_loaded": 325}`.

## Notes
`NOTES.md` covers what broke, what I changed, what I threw away, and what I could not do.
Built with AI assistance (Claude); prompts are in the submission form.
