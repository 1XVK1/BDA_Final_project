"""Simple event normalization and deduplication for the academic demo."""
from __future__ import annotations

import csv
import hashlib
import math
import re
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

STOP_WORDS = {"taipei", "the", "and", "a", "an", "night", "weekend"}


def normalize_title(title: str) -> str:
    title = title.lower().replace("-", " ")
    title = re.sub(r"[^a-z0-9\u4e00-\u9fff ]+", " ", title)
    tokens = [t for t in title.split() if t not in STOP_WORDS]
    return " ".join(tokens)


def canonical_key(row: Dict[str, str]) -> Tuple[str, str, str]:
    # Round to hour so cross-listed records with small jitter can match.
    start = datetime.fromisoformat(row["start_time"])
    rounded = start.replace(minute=0, second=0, microsecond=0)
    return (normalize_title(row["title"]), row["venue"].strip().lower(), rounded.isoformat(timespec="minutes"))


def fingerprint(row: Dict[str, str]) -> str:
    base = "|".join([row["title"], row["venue"], row["start_time"], row["source_name"]])
    return hashlib.sha1(base.encode("utf-8")).hexdigest()[:12]


def deduplicate(rows: Iterable[Dict[str, str]]) -> tuple[List[Dict[str, str]], int]:
    seen: Dict[Tuple[str, str, str], Dict[str, str]] = {}
    duplicates = 0
    for row in rows:
        key = canonical_key(row)
        if key in seen:
            duplicates += 1
            seen[key]["merged_sources"] += "; " + row["source_name"]
            seen[key]["source_count"] = str(int(seen[key]["source_count"]) + 1)
            continue
        clean = dict(row)
        clean["canonical_id"] = "evt_" + hashlib.sha1("|".join(key).encode("utf-8")).hexdigest()[:10]
        clean["source_fingerprint"] = fingerprint(row)
        clean["merged_sources"] = row["source_name"]
        clean["source_count"] = "1"
        seen[key] = clean
    return list(seen.values()), duplicates


def read_csv(path: str | Path) -> List[Dict[str, str]]:
    with Path(path).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(rows: Iterable[Dict[str, str]], path: str | Path) -> int:
    rows = list(rows)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return 0
    fields = list(rows[0].keys())
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)
