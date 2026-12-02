# SKYNET 5B RPO video: what we will include, what we won't, and why

Prepared 11 Nov 2026 in response to Clint's "SKYNET 5B RPO Scenario Script — 7-Day Wargame" and "Timelines and Capture List".

## In short

We will make the video. It tells the same story: RED-1 parks next to SKYNET 5B, circles closer over several days, gets inside one mile, then jams the X-band uplink, and the closing question is what you would do next.

We won't build the full 7-day wargame behind it. The 89 timed events become five story beats. Each beat is filmed from its own short scenario and the beats are cut together. That is how our earlier videos (ICEYE, GPS jamming at GEO) were made.

The video will run about **3:30 to 4:15** rather than 90 seconds, so each beat has time to land.

## Why we are scoping it this way

**Seven days can't run as one simulation.** Our simulation stays useful up to about 10 times real speed. Above that, manoeuvres, attitude slews, captures and jamming stop behaving well. Pure orbit coasting, with nothing happening, can run at 50 to 100 times and be sped up further in the edit. A single run from Day 1 to Day 7 at those speeds would take far longer than the video is worth, so each key moment is staged as its own starting state and the days are covered by cuts.

**Time budget.** We have less than a week, alongside existing technical work. Building the sensor network, the NATO data flow and the White cell injects as working simulation would take weeks.

**Public video.** It is aimed at NATO and US audiences, with the NATO Space Centre of Excellence in Toulouse as the likely audience. It needs to stay publishable, which affects naming (see below).

**Some things in the script are not shown by any existing view.** Ground-telescope brightness, the bistatic radar's range-Doppler plot, the NSpOC fused picture and link maps are not things Studio renders today. Where they matter to the story they become charts or on-screen graphics.

## The five beats we will show

| Beat | Days | What the viewer sees | Where it comes from |
| --- | --- | --- | --- |
| 1. Why 5B matters | before D1 | SKYNET 5B alone in GEO, UK and NATO secure communications | Studio |
| 2. Red parks and listens | D1 to D2 | RED-1 stops about 150 km east, then about 60 km, and turns a sensor toward 5B | Studio, two staged scenarios |
| 3. Red circles and tightens | D3 to D5 | RED-1 in a loop around 5B that shrinks each day, plus a range-versus-day chart | Studio, three staged scenarios, and a generated chart |
| 4. Blue inspector images the intruder | D5 | An operator points a Blue inspector's camera at RED-1, captures and downlinks the image | Space Range Operator and Studio |
| 5. Inside one mile, then jamming | D6 to D7 | RED-1 inside 1.6 km, its antenna turns onto 5B, 5B's link degrades, Blue changes frequency and Red follows, then attribution and the closing question | Studio and Space Range Operator |

Beats 4 and 5 are where we show the software doing real work rather than animation. The inspector tasking is a live command chain, and the jamming is a real effect: RED-1's jammer degrades 5B's link in the Operator, and Red follows Blue's frequency change. These map to Clint's B-23, R-17 to R-20 and B-33.

## Clint's 14 captures, one by one

| Capture | Decision | Why |
| --- | --- | --- |
| C01 Establishing | **Keep** | Straightforward in Studio |
| C02 Red arrives, stops at 150 km | **Keep, changed** | Shown as a staged stop rather than a live burn. Uplink cones become an on-screen graphic |
| C03 Predicted versus actual track | **Cut** | Needs an extra build for one short beat. "Detected in 15 minutes" can be said in narration |
| C04 Close to 60 km | **Keep** | Staged scenario. Range readout added in the edit |
| C05 Ground telescope, RED-1 brightens | **Optional graphic** | Studio does not render brightness from the ground. A synthetic two-dot frame can be added if the editor has time |
| C06 Ellipse begins | **Keep** | The orbit geometry is easy. A camera locked to 5B still needs testing; if that doesn't work, the range chart carries the shrinking loop |
| C07 Fusion, sight lines converge | **Reduce** | Kept as narration and the range chart. Sensor sight lines are not confirmed in Studio |
| C08 Inspector pass | **Keep, expanded** | One of the two Operator proof points |
| C09 Tracks merge, radar separates | **Narration only** | No telescope or radar view to film. One line of narration ("from the ground, the two objects blur into one") |
| C10 Inside 1 mile | **Keep** | Staged geometry. The 1.6 km sphere is an edit overlay |
| C11 Antenna turns | **Keep** | RED-1's jammer slews onto 5B automatically when the scenario starts |
| C12 Jamming effect | **Keep, real** | Live jammer in the Operator. The spectrum display and the ground link map are graphics |
| C13 Attribution, full sensor web | **Reduce** | A Studio hold with an "ATTRIBUTED" caption rather than every sight line |
| C14 Close | **Keep** | |

## What we are not including, and why

These are all valuable for a training exercise. They don't need to be simulated for the video to tell the story.

| Not simulated | Why | How it still appears |
| --- | --- | --- |
| The NATO data flow: national release, AXE, NSpOC fusion, release delays, collection requests accepted or declined | Process, not something a camera sees. Weeks to build as working logic | Narration: "fused at NATO's Space Operations Centre" |
| White cell injects: weather, outages, withheld feed, media query, Council inject | They exist to stress a training audience, which a video doesn't have | Dropped, apart from the closing question |
| Manoeuvre alerts generated from residuals, and the growing detection latency | Needs a full tracking and detection model | Can be a caption if wanted ("detected 90 minutes late") |
| Ground telescope detection limits, light curves, blending and cross-tagging | Not modelled for ground sensors in Space Range | One narration line |
| Bistatic radar and MEO sensor passes | Same reason | Mentioned in narration as part of the fused picture |
| Exact effect numbers (+3 dB bursts, +12 dB sustained, 70% of links lost) | The jamming is real but these specific numbers are White adjudication, not outputs we can show | On-screen text, marked as illustrative |
| All 20 Red burns | The days are covered by cuts between staged states | Range chart shows the full closure from 405 km to 1.4 km |

## Names and claims

- We will use **real public names** where they are already public: SKYNET 5B (NORAD 32294), and LUCH/OLYMP 2 as the pattern RED-1 is modelled on.
- **Blue sensors and the inspector stay generic** ("Blue inspector", "hosted GEO sensor") so nothing points at real national systems.
- In line with the script's own "real versus notional" table, **the approach inside about 20 km and the on-orbit jamming are labelled as notional** on screen and in the end card. The real vehicle's reported standoffs are tens of km, and no on-orbit jamming by it has been reported.

## Differences from the original script

- **Longer.** About 3:30 to 4:15 instead of 90 seconds. Clint's narration is kept in spirit but expanded so it isn't rushed.
- **Not every shot comes straight from the simulation.** The script says every shot can be captured from the twin. In practice the range chart, the telescope frame, the 1-mile sphere, the spectrum display and the link map are edit graphics.
- **Size exaggeration.** Spacecraft are drawn about 400 times larger than true size so they are visible at GEO, rather than the 1,000 times in the production notes. The setting can be changed.

## Status

- The filming kit is in `scenarios/Videos/Skynet 5B RPO/` in space-range-scripts: eight scenario files, narration, filming notes, an edit checklist and the range chart frames.
- The scenario files pass an offline check, which confirms the inspector camera, the jammer, team frequencies and logins are set up as intended.
- **Not yet tested live in Studio.** Two things decide the final look: whether the camera can follow 5B so the loop reads as a loop, and how strongly the jammer degrades 5B's link in the Operator. Both are the first job before filming.

## What we need from you

1. Are you happy with the five beats and the cuts listed above?
2. Is a 3:30 to 4:15 runtime acceptable?
3. Are you comfortable with RED-1 described on screen as "a Russian collection satellite" following the LUCH/OLYMP 2 pattern, with the close approach and jamming marked as notional?
4. Is there any capture above you consider essential that we have marked as cut or reduced?
