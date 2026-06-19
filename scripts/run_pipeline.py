from pathlib import Path
import json
import sys
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ingest.fetch_sources import load_sample_events, write_raw_snapshot
from src.processing.deduplicate import deduplicate, write_csv
from src.processing.score_competition import score_events

DATA = ROOT / "data" / "sample_events.csv"
OUT = ROOT / "outputs"


def main() -> None:
    raw = load_sample_events(DATA)
    raw_count = write_raw_snapshot(raw, OUT / "raw_events.csv")
    canonical, duplicates = deduplicate(raw)
    canonical_count = write_csv(canonical, OUT / "canonical_events.csv")
    scored = score_events(canonical)
    write_csv(scored, OUT / "competition_scores.csv")
    venues = {r["venue"] for r in canonical}
    starts = sorted(r["start_time"] for r in canonical)
    summary = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "raw_events": raw_count,
        "duplicates_removed": duplicates,
        "canonical_events": canonical_count,
        "duplicate_ratio": round(duplicates / raw_count, 3),
        "mapped_venues": len(venues),
        "time_window_start": starts[0],
        "time_window_end": starts[-1],
        "highest_competition_score": max(int(r["competition_score"]) for r in scored),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
