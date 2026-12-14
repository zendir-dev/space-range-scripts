# Operator smoke takes — Scene 4 and Scene 5

Offline JSON validation:

```powershell
python "scenarios/Videos/Skynet 5B RPO/scripts/generate_scenarios.py"
python "scenarios/Videos/Skynet 5B RPO/scripts/smoke_check.py"
```

Then run these live takes once in Studio + Operator. Stop if either fails before filming the rest.

## Scene 4 — inspector imaging

1. Load `config/section_4.json`. Confirm title contains `Scene 4 Inspector`.
2. Sim speed **≤8×**.
3. Operator: Blue / `525001` / `SKYNET5B`.
4. Select **Blue Inspector**.
5. Guidance → relative → target component `OTC-INS Optical Tracking Camera` → spacecraft **RED-1** → apply.
6. Wait for slew. Camera FOV ~2–5°.
7. Capture → name `RED1_Inspect`.
8. Downlink (Madrid / London / Athens should be available at GEO).
9. Confirm an image product appears. Studio: chase exterior of inspector with 5B + RED-1 visible.

**Pass:** guidance accepted, image captured and downlinked, RED-1 readable in frame or clearly attempted.

## Scene 5 — jammer and link loss

1. Load `config/section_5.json`. Confirm title contains `Scene 5`.
2. Sim speed **≤10×**. Let T+20 s jammer slew fire (or wait until wheels settle).
3. Operator: **Red** / `525002` / `RED1RPO`. Select **RED-1**.
4. Jammer → active on **8000 MHz** (Blue frequency). Raise power if needed.
5. Switch to **Blue**. Select **SKYNET 5B**. Confirm downlink / telemetry degrades or drops.
6. Blue: change frequency via telemetry (e.g. 8010 MHz).
7. Red: update jammer frequencies to follow. Confirm Blue is hit again.

**Pass:** Red can start jammer; Blue link degrades on 8000 MHz; frequency follow is demonstrable.

## If Studio is unavailable

`smoke_check.py` still gates payload and team wiring. Record the live Operator result here when first run:

| Take | Date | Result | Notes |
| --- | --- | --- | --- |
| Offline JSON (`smoke_check.py`) | 2026-11-11 | PASSED | Inspector camera/LRF, jammer, Blue 8000 MHz, Red team wiring |
| Scene 4 inspector (live Studio) | | pending | Studio MCP unavailable in this session; run locally |
| Scene 5 jammer (live Studio) | | pending | Studio MCP unavailable in this session; run locally |
