# SKYNET 5B RPO: scenario summary and first-pass feasibility

Source: `source/scenario_script.md` and `source/timelines_and_capture_list.md` (extracted from Clint's docx and xlsx, 10 Nov 2026).

## The story in one paragraph

Over seven days a Russian GEO collection satellite, RED-1 (modelled on LUCH/OLYMP 2), closes from 405 km to inside one statute mile (1.6 km) of SKYNET 5B, the UK military communications satellite at 25°E that NATO depends on for secure satcom. It listens first, then images, then jams 5B's X-band uplink on Day 7. NATO never loses custody, but every sensor sees only part of the picture. Attributing the jamming to RED-1 depends on fusing ground optical, ground radar, MEO and GEO space sensors, an inspector satellite and 5B's own telemetry.

The line the video leaves behind: *"By 0410, NATO attributes the attack to a satellite one mile away. What would you do next?"*

## Two deliverables are described

The documents describe two different things, and they are very different amounts of work.

1. **A 7-day wargame digital twin.** This has 89 timed events across the Red, Blue and White cells, eleven Blue sensors, NATO data-release delays, collection requests that nations accept or decline, weather and outage injects, manoeuvre detection from residuals, cross-tagging, a bistatic radar, and grading against "prevent, detect, counter, respond". This is a training product.
2. **A 90-second video.** This is eight narrated shots, broken into 14 captures (C01 to C14) in the capture list. Every capture is a self-contained window of sim time with its own camera, overlay text and narration line.

Our past work (ICEYE, GPS jamming at GEO) is the second kind: short clips from separate scenario files, cut together. **This summary assumes the video is the target.** The wargame material is useful background, but we would not build it as a playable exercise.

## Phases and geometry

| Phase | Days | RED-1 relative to 5B | What Red does | What Blue sees |
| --- | --- | --- | --- | --- |
| Approach | D1 0000Z | 405 km east, drifting west 0.5°/day (39 km above GEO), already in 5B's 5.2° plane | Nothing yet | GEO-HP-1 custody, ground optical baseline |
| Survey | D1 to D2 | Stops at 150 km (1.4 m/s), then 60 km (0.46 + 0.46 m/s) | Passive RF survey inside 5B's uplink beams; imager slews toward 5B | Each stop detected within 15 to 30 min; 0.6 mag brightening when it turns |
| Circumnavigation | D3 to D5 | Natural-motion ellipse, one lap per day: 10×20 km, then 5×10 km, then 2.5×5 km with a 1 km cross-track offset | Images 5B from every side; ignores a safety-of-flight message | Radar, MEO and GEO-HP-1 fuse into a closed ellipse; GEO-SDA-1 inspector arrives D5 and images RED-1; ground optical blends the pair |
| Inside 1 mile | D6 | 1.8×3.6 km, then 0.7×1.4 km (whole ellipse inside 1.6 km) | Burns of 0.06 and 0.08 m/s | Detected 90 min late; GEO-SDA-1 flash report |
| Jamming | D7 | Holds 0.7×1.4 km | Antenna slews onto 5B (0205Z), three calibration bursts (0214Z), sustained X-band jamming (0251Z), follows Blue's frequency changes (0640Z) | 5B noise floor +3 dB then +12 dB; 70% of X-band links lost; no ground emitter found; GEO-SDA-1 detects X-band energy from RED-1; attributed 0410Z |

The total ΔV is about 4 m/s for the close approach, plus about 280 m/s to match planes before STARTEX, which White uses as the intent indicator.

## Cast

| Callsign | Role | Initial state |
| --- | --- | --- |
| SKYNET 5B | Blue target, UK MILSATCOM, X-band and UHF | GEO, 25.00°E, i = 5.2° |
| RED-1 | Russian collector with notional jammer | a = 42,203 km, 25.55°E, same plane as 5B |
| GEO-HP-1 | Hosted wide-field payload on an allied comsat | GEO, 28.0°E, i = 0° |
| GEO-SDA-1 | Blue inspector | 40 km below GEO, 22.8°E, drifting east 0.5°/day, same plane as 5B |
| MEO-SDA-1/2/3 | Optical payloads | 26,560 km, 55°, three planes |
| GND-OPT-1/2/3, GND-RDR-1/2, GND-RX-1, COM-OPT | Ground telescopes, radars, bistatic receiver, commercial network | Iberia, eastern Mediterranean, Horn of Africa, northern Norway, central Europe |
| 5B-OPS | 5B operator telemetry and spectrum monitoring | n/a |

## What we already have to build on

From reading `space-range-scripts`, the Space Range docs and the Studio source:

- **The ICEYE kit is the template.** It used separate staged scenario files per section, a Python generator with a `--check` mode, animated charts for things a 3D view cannot show, explicit "illustrative" captions, and a narration timing check. Most of that can be reused.
- **Jamming is real in Space Range.** There is a `Jammer` component, and the `jammer` command takes frequencies up to 10,000 MHz, so X-band (about 7.9 to 8.4 GHz) is in range. When it overlaps a team's frequency, that team's link degrades, and the operator sees missing or corrupt telemetry. That is the D7 effect, live in Operator.
- **"Jammer follows Blue's frequency changes" is already scripted.** `src/jamming.py` has pulsed jamming plus a `frequencies_resolver` that re-reads the victim's frequency on every pulse. Blue rotating frequency with the `telemetry` command and Red following it is R-20 and B-39, more or less as written.
- **Sensors exist for the space-based parts.** These are `Camera`/`CCD` (inspector imagery of RED-1), `RADAR` and `Laser Range Finder` (range and range-rate), and `EM Sensor` (RF detection, the GEO-SDA-1 detection of X-band energy from RED-1).
- **Pointing.** `guidance` relative pointing (and the scheduled `Guidance` event) can slew RED-1's jammer or imager onto 5B, and GEO-SDA-1's camera onto RED-1.
- **Natural-motion ellipses need no thrust.** A small eccentricity difference at the same semi-major axis gives the 2:1 circumnavigation. Each ellipse size can be its own staged initial state, the way ICEYE staged inclinations.
- **GEO ground contact is continuous.** Madrid, London, Athens and similar stations see 25°E all the time, so the downlink timing problems from ICEYE go away.
- **Studio core has ground sensors.** `GroundSensorComputer` has Surveillance, Custody, Characterization and Search modes. Space Range scenario JSON does not expose them (its ground stations are comms only), but a Studio-native scene could use them.
- **Operator has a waterfall plot.** `CustomWaterfallPlot.jsx` is a frequency-versus-time spectrogram with a noise floor. I couldn't find it wired to any live telemetry yet.

## First-pass feasibility by capture

These ratings are a first pass and need checking in a live build, especially the items marked as needing a check.

**Easy** means existing capability. **Check** means it probably works but needs a test in Studio. **Edit** means a chart or overlay made in post, as ICEYE did. **Hard** means new Studio or Operator work.

| Capture | Shot | Rating | Notes |
| --- | --- | --- | --- |
| C01 | Establishing push-in to 5B at 25°E | Easy | Studio camera move; GEO belt ring may need a trail on a reference object |
| C02 | RED-1 drifts in and stops at 150 km; uplink cones | Easy / Edit | Drift comes from the semi-major axis offset. The stop is either a `thrust` command from the Python runner or a cut between two staged files. Uplink cones are an overlay |
| C03 | Predicted versus actual track diverge | Check | An unburned "ghost" copy of RED-1 would show the predicted track for free. The camera at GEO-HP-1 is a normal Studio view |
| C04 | Close to 60 km, range readout | Easy / Edit | Same as C02; range readout as an overlay unless Studio has one |
| C05 | Ground telescope frame, two dots, one brightens | Edit or Hard | Brightness and magnitude aren't rendered. Best as a synthetic frame, or a narrow-field camera stand-in |
| C06 | 10×20 km ellipse in a 5B-centred rotating frame | Check (key risk) | The geometry is easy. The question is whether a Studio camera and trail can be locked to 5B's LVLH frame. If not, use an animated plot from sim data, like the ICEYE chart |
| C07 | Ellipse shrinks to 5×10; sensor sight lines converge | Check / Edit | The shrink is a staged cut or a small burn. Sight lines depend on whether Studio can draw access or line-of-sight lines |
| C08 | GEO-SDA-1 passes 40 km below and images RED-1 | Easy | This is the natural Operator shot: relative guidance, capture, downlink, view the image of RED-1 |
| C09 | Ground optical merges; bistatic radar still shows two peaks | Edit | Synthetic telescope frame and range-Doppler plot |
| C10 | 1.6 km sphere; ellipse contracts inside it | Easy / Check | Staged geometry is easy. The sphere is either a scaled translucent mesh, if Studio has one, or an overlay |
| C11 | RED-1 antenna slews onto 5B; beam switches on | Easy / Check | The slew is a `Guidance` event. A beam visual depends on whether Studio renders the jammer's RF pattern |
| C12 | Spectrum jumps 12 dB; link icons go red, then priority links come back | Easy / Hard | Link loss and frequency hopping are live in Operator. A spectrum display needs the waterfall wired to telemetry, or an overlay. The ground link map is an overlay |
| C13 | Pull back to the full sensor web on the pair | Check / Edit | Same sight-line question as C07 |
| C14 | Hold and fade | Easy | |

**Roughly:** about half of the video is straightforward Studio or Operator footage. The ellipse view, the sight lines and the spectrum need a Studio check. The ground-telescope and radar views are charts or overlays.

## Likely out of scope

These are fine as narration or on-screen text, but not worth simulating:

- NATO process: AXE, NSpOC fusion, release delays, collection requests, classification tiers, the Council inject.
- Weather and outage injects; manoeuvre alerts generated from residuals; cross-tag handling.
- Ground optical detection gating (darkness, limiting magnitude, light curves) and the bistatic radar.
- MEO-SDA passes as real sensors (they could appear as moving objects with lines, but not as detection models).
- Exact link-budget numbers (+3 dB / +12 dB, "70% of links"). Space Range models link loss, but these numbers are adjudicated by White, so they go on screen as text.

## Things to verify early

1. **Sim speed at GEO.** The capture list implies 500× to 14,400× compression. ICEYE was capped at 8× because of LEO Euler integration error. GEO is far less sensitive, so RK4 with a larger step may allow hundreds of times real speed, but km-level relative motion has to hold over a day. Whatever Studio can't do gets sped up in the edit.
2. **Relative-frame camera and trails** for the ellipse shots (C06, C07, C10).
3. **Visual scale.** `visualization.scale` exists per spacecraft, so the script's 1,000× exaggeration should work. There is no GEO comsat mesh in the visual asset list (ZenSat, Landsat 8, MRO, Gateway Core, Second Stage), so 5B and RED-1 would borrow one unless a new mesh is made.
4. **Jamming direction.** The script says uplink jamming. Space Range jamming shows up as degraded downlink and telemetry for the victim team, so we should confirm how a jammer 1 km from the victim affects the link, and adjust the wording if needed.
5. **Line-of-sight or access lines and translucent spheres** in Studio.

## Operator or not

Using Space Range (and therefore Operator) buys four strong, real moments:

- GEO-SDA-1 imaging RED-1 (C08).
- RED-1's jammer taking 5B's link down live (C12).
- Blue changing frequency and Red following it (R-20).
- Optionally, 5B-OPS reading its own degraded telemetry.

Without Space Range, everything is Studio-native: orbits, cameras and overlays, with more freedom for visuals such as ground sensors. The jamming then becomes an overlay rather than a real effect.

A mixed approach probably fits best: Studio-native or Space Range scenes for the orbital-geometry clips, and Space Range with Operator for the inspector and jamming clips.

## Open questions

- Is the deliverable the 90-second video only, or is any part of the wargame expected to be playable?
- Do we want Operator footage? It is the strongest proof point for the jamming and the inspector, but it costs setup time.
- How much post-production (charts, overlays, synthetic sensor frames) is acceptable compared with "everything captured from the twin", which is what the script claims?
- Real names (SKYNET 5B, LUCH/OLYMP 2) or generic? The script marks the close approach and the jamming as notional.
- What time budget do we have, and who does the edit?
- Is there a target date or audience? The script suggests the NATO Space Centre of Excellence in Toulouse.
