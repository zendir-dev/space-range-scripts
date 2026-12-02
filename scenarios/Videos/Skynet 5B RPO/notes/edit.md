# Edit and capture checklist

Use this when filming and cutting. Every row is one take or one edit insert. Status starts as `To capture`.

Day counter and range readout should stay visible whenever the story advances.

| ID | Scene | Source | Speed | Shows | On-screen text | Narration beat | Status |
| --- | ---: | --- | ---: | --- | --- | --- | --- |
| E01 | 1 | `section_1.json` Studio | 8× or coast 50–100× | GEO push-in to 5B | `SKYNET 5B · 25°E · 35,786 km` | 5B / NATO satcom | To capture |
| E02 | 1 | `section_1.json` Studio | 8× | Quiet single-asset hold | `Nominal GEO` | Quiet routine | To capture |
| E03 | 2 | `section_2.json` Studio | ≤10× | 150 km park; Earth-point | `DAY 1 · 150 km` | Stops and listens | To capture |
| E04 | 2 | post overlay | n/a | Listening cones (optional) | `RF survey` | (under E03) | To capture |
| E05 | 2 | `section_2b.json` Studio | ≤10× | 60 km; imager slew to 5B | `DAY 2 · 60 km` | Closes and turns | To capture |
| E06 | 2 | post / synthetic | n/a | Telescope two-dot brighten (optional) | `+0.6 mag (illustrative)` | (under E05) | To capture |
| E07 | 3 | `section_3.json` Studio | 8× | 10×20 km ellipse geometry | `DAY 3 · 10 × 20 km` | Circumnavigation begins | To capture |
| E08 | 3 | `videos/chart_frames/` @ 20 fps (or `videos/media/range-chart.mp4` if ffmpeg available) | n/a | Range vs day sweep | chart HUD | Shrink over days | Ready |
| E09 | 3 | `section_3b.json` / `section_3c.json` Studio | 8× | Tighter ellipses | `DAY 4–5 · ellipse shrink` | RPO confirmed | To capture |
| E10 | 4 | `section_4.json` Operator | ≤8× | Guidance relative to RED-1 | `BLUE INSPECTOR` | Task inspector | To capture |
| E11 | 4 | `section_4.json` Operator + Studio | ≤8× | Capture / downlink / exterior | `ILLUSTRATIVE IMAGERY` | Image the intruder | To capture |
| E12 | 5 | `section_5.json` Studio | ≤10× | Inside 1.6 km | `DAY 6 · INSIDE 1 MILE` | WEZ | To capture |
| E13 | 5 | `section_5.json` Studio | ≤10× | Jammer face slew | `DAY 7 · 0205Z` | Antenna turns | To capture |
| E14 | 5 | `section_5.json` Operator Red→Blue | ≤10× | Jammer on / link loss / hop | `X-BAND JAMMING (NOTIONAL)` | Jam and follow | To capture |
| E15 | 5 | Studio hold + end card | n/a | Pair + fade | `ATTRIBUTED · Your move` | What would you do? | To capture |

## Cut order

E01 → E02 → E03 (+E04) → E05 (+E06) → E07 → E08 → E09 → E10 → E11 → E12 → E13 → E14 → E15.

## Disclosures that must appear

- Scene 3–5 close geometry: `ILLUSTRATIVE PHASING — NOT A HISTORICAL APPROACH`
- Scene 5 jam: `X-BAND JAMMING (NOTIONAL)`
- End card: public 5B / LUCH pattern; close-in and jam notional; Blue sensors generic

## Runtime budget

| Scene | Edit target |
| --- | ---: |
| 1 | 25–35 s |
| 2 | 40–50 s |
| 3 | 50–70 s |
| 4 | 40–55 s |
| 5 | 55–75 s |
| **Total** | **~3:30–4:15** (up to ~5:00) |
