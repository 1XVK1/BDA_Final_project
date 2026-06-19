# Evidence Log

This file documents the academic evidence process without exposing the full product roadmap.

## Public-source fragmentation

Event organizers in Taipei/New Taipei can manually check multiple public sources, for example:

- KKTIX event listings: https://kktix.com/events
- OPENTIX events: https://www.opentix.life/
- ACCUPASS events: https://www.accupass.com/
- Taipei Travel events: https://www.travel.taipei/
- New Taipei City culture/event pages: https://www.culture.ntpc.gov.tw/

These sources are useful for discovery, but the academic demo focuses on the missing cross-source analytics layer: time-location competition, duplicate removal, venue density, and organizer-facing reports.

## Demand claim used in the report

The initial claim is intentionally narrow: small organizers and venues may pay for reduced manual checking and better scheduling decisions. This is a wedge, not a claim that all consumers need another event app.

## Prototype evidence

Run:

```bash
python scripts/run_pipeline.py
```

Then copy `outputs/summary.json` into the report. This demonstrates that raw public-style event records can be refined into canonical events and competition scores.
