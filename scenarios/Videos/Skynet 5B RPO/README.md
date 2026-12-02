# SKYNET 5B RPO

A Space Range filming kit for a **3–4 minute** cut-based video (up to ~5 minutes) about a Russian GEO collection satellite (RED-1, LUCH/OLYMP 2 pattern) closing on **SKYNET 5B**, then jamming its X-band uplink.

Seven days are **not** simulated end-to-end. Each major beat is a staged scenario JSON. Studio carries geometry; Operator carries inspector imaging and live jamming. Charts and overlays cover multi-day compression and sensor views Studio cannot show.

## Layout

```
Skynet 5B RPO/
  README.md
  documents/           Original Clint docx + xlsx
  source/              Markdown extracts of the source files
  notes/
    decisions.md       Locked scope and constraints
    summary.md         First-pass feasibility
    narrative.md       Spoken script and shot list
    filming.md         Camera, Operator, speed doctrine
    smoke_check.md     Live Operator smoke takes
    edit.md            Capture/edit checklist
  config/              Generated Studio scenario JSON
  scripts/
    generate_scenarios.py
    make_chart.py
    smoke_check.py
  videos/              Chart frames / media (gitignored content)
```

## Generate

From the repository root:

```powershell
python "scenarios/Videos/Skynet 5B RPO/scripts/generate_scenarios.py"
python "scenarios/Videos/Skynet 5B RPO/scripts/generate_scenarios.py" --check
python "scenarios/Videos/Skynet 5B RPO/scripts/make_chart.py"
python "scenarios/Videos/Skynet 5B RPO/scripts/smoke_check.py"
```

## Scenes

| File | Beat |
| --- | --- |
| `section_1.json` | Establish 5B |
| `section_2.json` / `section_2b.json` | Survey 150 km → 60 km |
| `section_3.json` / `3b` / `3c` | Ellipse shrink stages |
| `section_4.json` | Blue inspector images RED-1 |
| `section_5.json` | Inside 1 mile + jam |

## Logins

| Team | ID | Password |
| --- | ---: | --- |
| Blue | 525001 | SKYNET5B |
| Red | 525002 | RED1RPO |

Blue RF frequency is **8000 MHz** (X-band stand-in for the jam demo).

## Speed doctrine

- **≤10×** for thrust, guidance, capture, jammer, Operator.
- **50–100×** only for dead orbit coast, then retime in the edit.
- Day jumps = reload next JSON.
