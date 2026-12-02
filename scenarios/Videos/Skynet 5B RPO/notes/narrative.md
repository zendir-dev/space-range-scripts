# SKYNET 5B RPO — video script

Capability: **GEO RPO custody and attribution**. Scenario: RED-1 (LUCH/OLYMP 2 pattern) against SKYNET 5B.

Target duration: **3:30–4:15** cutting short; up to **~5:00** if narration needs air.

Every shot owns exactly one narration paragraph. Record each section separately from `config/`. Do not try to run seven days in one simulation.

The story is:

> A collection satellite parks near a NATO-critical communications bird, circles closer over days, then jams its X-band uplink from inside one mile. When do you call the pattern hostile, and what can you still do?

---

## Recording style

- **Studio** for orbital geometry, trails, labels, time compression on coasting shots, cinematic views.
- **Operator** for inspector tasking (Scene 4) and jammer / link loss / frequency follow (Scene 5).
- Keep Operator shots short: command → cut to result.
- Do not film mouse travel, loading screens or scenario setup.
- Each section JSON is a clean retake point. Reload rather than rebuild by hand.
- Day counter and range readout stay on screen whenever the story moves in range or day.

### Narration timing

- Roughly **150 words per minute** plus about two seconds of air per paragraph.
- Record narration first; let delivery set the cut length.
- Capture 2–3 seconds of clean handles before and after every take.

### Sim speed (do not break this)

| Mode | Max sim speed | Use |
| --- | ---: | --- |
| Action | **10×** | Thrust, guidance slew, capture, jammer, Operator interaction |
| Coast | **50–100×** | Dead orbit only (no events). Retime further in the edit |
| Day jump | n/a | Reload next section JSON; never “run until Day 7” |

---

# Spoken narration

About 520–580 words. At 150 wpm that is roughly 3:30–3:50 of voice; the rest is air for commands, chart holds and disclosure.

## Scene 1 — Establish

Load: `config/section_1.json`

### Shot 1 — The asset

> Geostationary orbit, twenty-five degrees east. SKYNET 5B carries secure communications for UK and NATO forces. NATO owns no satellites of its own — it buys this service. An attack on 5B is an attack on Alliance command and control.

### Shot 2 — Quiet GEO

> At first the picture looks quiet. One bird, one slot, one predictable routine.

---

## Scene 2 — Survey

Load: `config/section_2.json` (150 km), then `config/section_2b.json` (60 km)

### Shot 1 — Red arrives and stops

> Day one. A Russian collection satellite — the same pattern as LUCH Olymp — stops about one hundred and fifty kilometres east of 5B and starts listening inside the uplink beams of the ground terminals.

### Shot 2 — Closes to 60 km and turns

> Day two. It closes to sixty kilometres and turns a sensor toward 5B. From the ground, that can look like a brightness step. Intent is still ambiguous — but the stop next to a military comsat is not routine drift.

---

## Scene 3 — Ellipse

Load: `config/section_3.json`, then `section_3b.json`, then `section_3c.json`. Centrepiece: `videos/media/range-chart.mp4`.

### Shot 1 — Circumnavigation begins

> Days three and four. Red inserts into a natural-motion ellipse around 5B — circling once a day without further thrust — and starts imaging from every side.

### Shot 2 — The chart (range versus day)

> Each day the ellipse shrinks. Twenty kilometres. Ten. Five. No single burn looks decisive. Together they are a deliberate approach.

### Shot 3 — Tight geometry

> Radar, hosted GEO sensors and MEO optical each see part of the motion. Fused, they show a closed ellipse: rendezvous and proximity operations, not coincidence.

---

## Scene 4 — Inspector

Load: `config/section_4.json`

### Shot 1 — Task the inspector

> Day five. A Blue inspection satellite is tasked onto the pair. Through the Space Range Operator, the team points its camera at the intruder.

### Shot 2 — Capture and downlink

> Resolved imagery of RED-1 comes down on the next pass — antennas, apertures, and how close it really is. From the ground, the two objects are already starting to blur into one.

---

## Scene 5 — WEZ and jam

Load: `config/section_5.json`

### Shot 1 — Inside one mile

> Day six. Red settles into an ellipse that stays wholly inside one statute mile — the weapons engagement zone. Custody is still held. Options are running out.

### Shot 2 — Antenna turns

> Day seven, zero two zero five Zulu. Its transmit antenna slews onto 5B.

### Shot 3 — Jamming (Operator)

> Noise floods 5B’s X-band uplink. Links drop. Blue changes frequency. Red follows. No ground emitter is found in the shared footprint.

### Shot 4 — Attribution and question

> By zero four ten, the attack is attributed to a satellite one mile away. Close approach and jamming here are illustrative — the real pattern stops at larger standoffs. If this were your spacecraft: what would you do next?

---

## Optional cold open (3–5 s)

> A jam may be the final alert. The intent to create it can be visible days earlier.

## Optional product close

> Zendir lets operators rehearse custody, tasking and attribution against realistic spacecraft systems — before the same pattern appears around a real asset.

## End-card text (on-screen only)

> SKYNET 5B: public catalogue (NORAD 32294). RED-1 modelled on the public LUCH/OLYMP 2 pattern. Close approach inside ~20 km and on-orbit X-band jamming are notional. Blue sensors are generic training labels.

---

# Per-scene shot lists

## Scene 1 — Establish (~25–35 s)

| Shot | Edit | Where | Narration beat |
| --- | ---: | --- | --- |
| 1 | 18–22 s | Studio | 5B / NATO satcom |
| 2 | 7–10 s | Studio | Quiet routine |

## Scene 2 — Survey (~40–50 s)

| Shot | Edit | Where | Narration beat |
| --- | ---: | --- | --- |
| 1 | 20–25 s | Studio | 150 km stop / listening |
| 2 | 18–22 s | Studio | 60 km / sensor turn |

## Scene 3 — Ellipse (~50–70 s)

| Shot | Edit | Where | Narration beat |
| --- | ---: | --- | --- |
| 1 | 14–18 s | Studio | Ellipse begins |
| 2 | 22–28 s | Chart | Shrink over days |
| 3 | 14–18 s | Studio | RPO confirmed |

## Scene 4 — Inspector (~40–55 s)

| Shot | Edit | Where | Narration beat |
| --- | ---: | --- | --- |
| 1 | 18–24 s | Operator | Point camera |
| 2 | 20–26 s | Operator + Studio | Capture / downlink / exterior |

## Scene 5 — WEZ and jam (~55–75 s)

| Shot | Edit | Where | Narration beat |
| --- | ---: | --- | --- |
| 1 | 12–16 s | Studio | Inside 1 mile |
| 2 | 10–14 s | Studio | Antenna slew |
| 3 | 20–26 s | Operator | Jam / hop / link loss |
| 4 | 12–16 s | Studio | Attribution / question |
