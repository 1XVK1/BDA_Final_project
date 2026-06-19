"""Competition scoring for local event planning.

Score intuition: an event faces more competition if many nearby events happen
within a short time window, especially in the same category.
"""
from __future__ import annotations

import csv
import math
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def score_events(events: List[Dict[str, str]], radius_km: float = 3.0, window_hours: float = 4.0) -> List[Dict[str, str]]:
    scored = []
    for e in events:
        start = datetime.fromisoformat(e["start_time"])
        lat, lon = float(e["lat"]), float(e["lon"])
        nearby = 0
        same_category = 0
        for other in events:
            if other["canonical_id"] == e["canonical_id"]:
                continue
            dt_hours = abs((datetime.fromisoformat(other["start_time"]) - start).total_seconds()) / 3600
            if dt_hours > window_hours:
                continue
            dist = haversine_km(lat, lon, float(other["lat"]), float(other["lon"]))
            if dist <= radius_km:
                nearby += 1
                if other["category"] == e["category"]:
                    same_category += 1
        score = min(100, nearby * 18 + same_category * 22)
        rec = dict(e)
        rec["nearby_competing_events"] = str(nearby)
        rec["same_category_competitors"] = str(same_category)
        rec["competition_score"] = str(score)
        scored.append(rec)
    return scored


def read_csv(path: str | Path) -> List[Dict[str, str]]:
    with Path(path).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(rows: Iterable[Dict[str, str]], path: str | Path) -> int:
    rows = list(rows)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return 0
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)
