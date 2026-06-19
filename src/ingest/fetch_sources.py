"""Academic demo ingestion layer.

In the real system, this module would fetch from public APIs or approved pages.
For the course submission, it reads a reproducible sample CSV so graders can run
it without accounts, scraping, or network access.
"""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, Iterable, List

RAW_FIELDS = [
    "raw_id", "title", "venue", "address", "lat", "lon", "start_time", "end_time",
    "category", "source_name", "source_url", "price_ntd",
]


def load_sample_events(path: str | Path) -> List[Dict[str, str]]:
    path = Path(path)
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_raw_snapshot(events: Iterable[Dict[str, str]], out_path: str | Path) -> int:
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rows = list(events)
    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=RAW_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)
