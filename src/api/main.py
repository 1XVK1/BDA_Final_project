from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import List, Dict
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs"
app = FastAPI(title="EventPulse Taipei Academic Demo")


def read_csv(name: str) -> List[Dict[str, str]]:
    path = OUT / name
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@app.get("/api/health")
def health():
    return {"status": "ok", "note": "Run scripts/run_pipeline.py before opening analytics endpoints."}


@app.get("/api/events")
def events():
    return read_csv("canonical_events.csv")


@app.get("/api/competition")
def competition():
    rows = read_csv("competition_scores.csv")
    rows.sort(key=lambda r: int(r.get("competition_score", 0)), reverse=True)
    return rows


@app.get("/api/summary")
def summary():
    path = OUT / "summary.json"
    if not path.exists():
        return {"error": "summary.json not found. Run scripts/run_pipeline.py first."}
    return json.loads(path.read_text(encoding="utf-8"))


@app.get("/", response_class=HTMLResponse)
def dashboard():
    return """
<!doctype html>
<html>
<head>
  <title>EventPulse Taipei Demo</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 36px; }
    table { border-collapse: collapse; width: 100%; margin-top: 18px; }
    th, td { border: 1px solid #ddd; padding: 7px; font-size: 13px; }
    th { background: #eef5ff; text-align: left; }
    .card { border: 1px solid #ddd; padding: 16px; border-radius: 10px; margin-bottom: 16px; }
  </style>
</head>
<body>
  <h1>EventPulse Taipei Academic Demo</h1>
  <div class="card">
    <p>This demo monetizes public local-event data by turning raw listings into organizer-facing competition intelligence.</p>
    <p>API: <a href="/api/summary">summary</a> | <a href="/api/events">events</a> | <a href="/api/competition">competition</a></p>
  </div>
  <h2>Highest competition events</h2>
  <table id="tbl"><thead><tr><th>Score</th><th>Title</th><th>Venue</th><th>Time</th><th>Category</th><th>Nearby</th></tr></thead><tbody></tbody></table>
  <script>
    fetch('/api/competition').then(r => r.json()).then(rows => {
      const body = document.querySelector('#tbl tbody');
      rows.slice(0, 12).forEach(r => {
        body.innerHTML += `<tr><td>${r.competition_score}</td><td>${r.title}</td><td>${r.venue}</td><td>${r.start_time}</td><td>${r.category}</td><td>${r.nearby_competing_events}</td></tr>`;
      });
    });
  </script>
</body>
</html>
"""
