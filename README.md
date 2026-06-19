# EventPulse Taipei

**EventPulse Taipei** is an academic Big Data Systems final-project demo. It shows how public local-event data can be refined into a monetizable B2B data product for small event organizers, venues, and local marketers.

The product question is:

> When and where should I host an event so that I avoid unnecessary competition and reach the right audience?

This repository is intentionally a **thin academic demo**. It does not contain a full consumer product roadmap or proprietary data-source strategy.

## What the system does

1. Reads public-style event listings from `data/sample_events.csv`.
2. Stores a raw snapshot in `outputs/raw_events.csv`.
3. Normalizes and deduplicates records into `outputs/canonical_events.csv`.
4. Computes a simple competition score using event time, venue coordinates, radius, and category.
5. Serves the result through a FastAPI demo dashboard and JSON API.

## Repository structure

```text
eventpulse-taipei/
  data/sample_events.csv
  docs/architecture.png
  docs/demand_survey_questions.md
  docs/evidence_log.md
  outputs/
  scripts/run_pipeline.py
  src/ingest/fetch_sources.py
  src/processing/deduplicate.py
  src/processing/score_competition.py
  src/api/main.py
  requirements.txt
```

## Run locally

```bash
python -m venv .venv
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
python scripts/run_pipeline.py
uvicorn src.api.main:app --reload
```

Open:

- Dashboard: http://127.0.0.1:8000/
- Summary: http://127.0.0.1:8000/api/summary
- Events: http://127.0.0.1:8000/api/events
- Competition scores: http://127.0.0.1:8000/api/competition

## Prototype run used in the report

The sample run generates:

- 42 raw event records
- 10 duplicate/cross-listed records removed
- 32 canonical events
- 24 mapped venues
- Time window: 2026-06-20T10:00 to 2026-07-11T13:00

Regenerate the exact numbers with:

```bash
python scripts/run_pipeline.py
cat outputs/summary.json
```

## Monetization model

The free layer can show a basic event map. The paid layer sells organizer-facing intelligence:

- competition heatmaps
- best-time recommendations
- venue density reports
- CSV/PDF report exports
- API access for larger customers

A practical initial price range is NT$99 per one-time report or NT$499-1,500 per month for small organizers.

## Data ethics and limitations

This demo uses reproducible sample data and does not scrape live websites. A production system should use official APIs, licensed feeds, partnerships, or scraping only where terms of service and robots.txt allow it. Personal data is not required for this academic version.

## Architecture

See `docs/architecture.png`.
