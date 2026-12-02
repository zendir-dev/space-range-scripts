# SKYNET 5B RPO: decisions

Answers and plan locks as of 11 Nov 2026.

| Topic | Decision |
| --- | --- |
| Deliverable | Cut-based **video only**. Not a playable 89-event wargame. |
| Runtime | **3–4 minutes** target (room up to ~5). Not limited to the script’s 90 s. |
| Structure | **Five story beats**, separate loadable scenario JSON per beat (ICEYE pattern). Day jumps = reload + overlay, never one continuous 7-day run. |
| Sim speed | **≤10×** when thrust, guidance, capture, jammer or Operator interaction runs. **~50–100×** only for dead orbit coast (no events), then retime further in the edit. |
| Space Range Operator | **Yes** for Scene 4 (inspector imaging) and Scene 5 (jamming / frequency follow / link loss). |
| Post-production | Charts and overlays are fine (range-vs-day chart, day/range readouts, listening cones, spectrum lower-thirds, 1.6 km sphere). |
| Names | Public: SKYNET 5B, NORAD 32294, LUCH/OLYMP 2 (as RED-1 model). Blue sensors stay generic (“Blue inspector”, “hosted GEO sensor”). Public video for US / NATO (Toulouse Space CoE). |
| Time budget | **Less than a week**, one editor. Build only scenes that carry the story. |
| Source files | Originals in `documents/`; markdown extracts in `source/`. |

## Five story beats only

1. **5B matters** — GEO at 25°E, UK/NATO satcom.
2. **Red parks nearby and listens** — ~150 km then ~60 km.
3. **Red circles and tightens** — natural-motion ellipse shrink (staged + chart).
4. **Blue inspector images the intruder** — Operator tasking + capture.
5. **Inside 1 mile → jam → attribution question** — live jammer in Operator.

NATO process, weather injects, residual alerts, bistatic radar and Council injects stay as narration or on-screen text.

## Evidence boundary (always qualify)

- SKYNET 5B slot and LUCH/OLYMP 2 pattern: public.
- Close approach inside ~20 km and on-orbit X-band jamming: **notional / illustrative**.
- Blue sensor names and performance: **generic / notional**.
