# SKYNET 5B RPO — filming notes

Internal filming kit for a **3–4 minute** cut-based video (up to ~5 minutes). Load and film each section separately. Do not run a continuous seven-day simulation.

## The line the video must leave behind

> If a collection satellite parks next to yours, circles closer over days, then jams you from inside one mile — when do you notice, and what can you still do?

## Generate and load

From the repository root:

```powershell
python "scenarios/Videos/Skynet 5B RPO/scripts/generate_scenarios.py"
python "scenarios/Videos/Skynet 5B RPO/scripts/generate_scenarios.py" --check
python "scenarios/Videos/Skynet 5B RPO/scripts/make_chart.py"
python "scenarios/Videos/Skynet 5B RPO/scripts/smoke_check.py"
```

Copy or load `config/section_*.json` in Studio. Every file is a clean retake point.

### Logins

| Team | Team ID | Password | Controls |
| --- | ---: | --- | --- |
| Blue | `525001` | `SKYNET5B` | SKYNET 5B, Blue Inspector |
| Red | `525002` | `RED1RPO` | RED-1 (jammer / imager for Scene 5) |

RED-1 is a Red-team craft (not neutral) so Operator can run the jammer live. Blue cannot command Red. Use Red login only for Scene 5 jammer takes; use Blue for Scene 4 and for showing link loss on 5B.

Blue RF frequency is **8000 MHz** (X-band stand-in). Jammer pulses must include that frequency.

## Sim speed doctrine

| Mode | Cap | Rule |
| --- | ---: | --- |
| Action | **≤10×** | Any thrust, guidance, capture, jammer, Operator click |
| Coast | **50–100×** | Orbit propagation only — no events firing |
| Edit | unlimited | Retime coasting footage; never raise step size to “buy” speed during action |

All generated scenarios ship at **8×** default with Euler `step_size` 0.1 s so action takes are safe out of the box. For a pure coast beauty pass, raise speed in the admin UI temporarily, film, then reset.

## Preflight before every take

1. Load the required section JSON; confirm the metadata title matches the scene.
2. Enable labels. Cyan/blue for 5B and Blue inspector; red/orange for RED-1.
3. Use **short comet-tail trails**, not full GEO rings (rings freeze the frame).
4. Exaggerate visual scale is already set in JSON (~GEO visibility). Do not also zoom until both craft are lost.
5. Put day counter + range readout on screen in the edit (Studio may not draw them).
6. Pause at a clean frame → start recording → resume.
7. Keep evidence captions ready for Scenes 3–5 (illustrative close approach / notional jam).

## Scene 1 — Establish

Load: `config/section_1.json`  
Studio only. Speed: 8× (or 50–100× coast if you want Earth rotation under a locked GEO view).

1. Frame Earth from ~80,000 km; push in toward the belt above 25°E.
2. Label `SKYNET 5B · 25°E · 35,786 km`.
3. End on a clean 5B-only frame for the Scene 2 cut.

No Operator. No RED-1 in this file.

## Scene 2 — Survey

Load: `config/section_2.json` (150 km), then `config/section_2b.json` (60 km).  
Studio primary. Speed: **≤10×** for the imager slew event; coast otherwise.

### section_2 (Day 1, 150 km)

1. Earth-fixed camera above 25°E, FOV covering ~500 km of belt.
2. Confirm RED-1 is ~150 km east of 5B.
3. Overlay: `DAY 1 · 150 km`. Optional listening-cone graphic in post.
4. A Guidance event at T+30 s holds RED-1 Earth-pointed (survey attitude). Film that as “listening,” not as hostile pointing yet.

### section_2b (Day 2, 60 km)

1. Same camera language as section_2 so the cut reads as a close-in.
2. Overlay: `DAY 2 · 60 km`.
3. At T+30 s a Guidance event points RED-1’s imager at 5B. Film the slew at ≤10×.
4. Optional: synthetic telescope inset (two dots, one brightens) in post — Studio does not model magnitude.

## Scene 3 — Ellipse

Load: `config/section_3.json` → `section_3b.json` → `section_3c.json`.  
Studio + **chart**. No Operator.

| File | Ellipse (radial × along-track) | Overlay |
| --- | --- | --- |
| section_3 | ~10 × 20 km | `DAY 3 · 10 × 20 km` |
| section_3b | ~5 × 10 km | `DAY 4 · 5 × 10 km` |
| section_3c | ~2.5 × 5 km | `DAY 5 · 2.5 × 5 km` |

1. Prefer a 5B-centred view. If Studio cannot lock an LVLH camera, shoot inertial close geometry and let the **range chart** carry the “circling / shrinking” read.
2. Short trails on RED-1. Run at 8×; speed the coast in the edit if the ellipse lap feels slow (one lap ≈ one sidereal day — you will **not** film a full lap live).
3. Insert `videos/media/range-chart.mp4` as Scene 3 Shot 2 (regenerate with `make_chart.py`).
4. Caption throughout close geometry: `ILLUSTRATIVE PHASING — NOT A HISTORICAL APPROACH`.

## Scene 4 — Inspector (Operator proof)

Load: `config/section_4.json`  
**Operator + Studio.** Speed: **≤5–8×** while interacting.

Blue login. Select `Blue Inspector`.

1. Guidance → relative → aim optical camera at `RED-1`.
2. Camera → FOV ~2–5°, then Capture → name `RED1_Inspect`.
3. Downlink when a European station is in view (GEO: effectively continuous for Madrid / London / Athens).
4. Studio chase shot of inspector with 5B + RED-1 in frame.
5. Caption: `BLUE INSPECTOR — GENERIC TRAINING ASSET` and `ILLUSTRATIVE IMAGERY`.

Smoke checklist: [smoke_check.md](smoke_check.md).

## Scene 5 — WEZ and jam (Operator proof)

Load: `config/section_5.json`  
Studio for geometry; **Operator** for jam and link loss. Speed: **≤10×**.

1. Studio: confirm RED-1 inside ~1.6 km of 5B. Overlay translucent 1-mile sphere in post if Studio has no mesh. Caption `DAY 6 · INSIDE 1 MILE`.
2. At T+20 s a Guidance event slews RED-1’s jammer face toward 5B — film the slew.
3. Log in as **Red**. Select RED-1 → Jammer → start on **8000 MHz** (and optionally neighbours). Power high enough to hurt the Blue link.
4. Cut to **Blue** on SKYNET 5B: telemetry / downlink degradation = the jam effect.
5. Blue: `telemetry` command to a new frequency (e.g. 8010). Red: update jammer frequencies to follow (R-20 beat).
6. Lower-thirds: `X-BAND JAMMING (NOTIONAL)`, `NO GROUND EMITTER FOUND`, `ATTRIBUTED`, `Your move`.

Do not claim a real on-orbit jam by LUCH/OLYMP 2.

## Edit rhythm

- Studio = geometry truth; Operator = agency; chart = multi-day compression.
- Cut on completed actions, not mouse travel.
- One clean command per Operator shot.
- Record clean plates without labels where possible.
- Day counter + range always visible when the story advances.

## Fast troubleshooting

| Symptom | Fix |
| --- | --- |
| RED-1 missing in Scene 1 | Expected — not in that file |
| Cannot jam from Blue | Log in as Red; RED-1 is Red-owned |
| Jam has no effect | Confirm jammer frequency overlaps Blue’s 8000 MHz; raise power; check line of sight |
| Ellipse does not “read” | Use the range chart; do not burn time on LVLH camera polish |
| Craft invisible at GEO | Confirm visualization scale in JSON; zoom in; exaggerate further in edit |
| Retake drifting | Reload the section JSON |
