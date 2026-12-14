# 1️⃣ Request

**Why this over product work:** Clint has written a detailed seven-day wargame script in which a Russian collection satellite, modelled on LUCH/OLYMP 2, closes on SKYNET 5B at 25°E. It parks within listening range, circles closer each day, gets inside one mile and then jams 5B's X-band uplink. The scenario was written for a US and NATO audience, with the NATO Space Centre of Excellence in Toulouse named as the natural home for it. It matters to that audience because NATO owns no satellites. It buys secure satellite communications from national systems such as the UK's SKYNET, and its own policy places those communications at the core of consultation, command and control. Jamming 5B is therefore an attack on an Alliance service, not only on a UK asset. The scenario also lines up with current NATO priorities: the 2022 Strategic Concept's "prevent, detect, counter, respond", the 2024 Washington Summit's commitment to bring space into planning and exercises, and the recognition that an attack in space could, case by case, trigger Article 5. A short public video that shows this threat played out in Zendir Studio, with a Blue operator tasking an inspector and responding to live jamming in Space Range Operator, shows exactly the capability this audience is looking for: a digital twin that can rehearse GEO proximity threats and attribution. It uses existing features and the ICEYE video pattern, so it takes less than a week and needs no new product build. The footage can be reused for NATO, UK and US defence engagements and events, and it is a credible opening for a larger wargame or training engagement built on Clint's full script. *[BD to confirm]*

**Why that date:** *[BD to fill]*

### Outcome

A 3:30 to 4:15 narrated video, cut from several short Studio and Space Range scenarios, based on Clint's SKYNET 5B RPO script. A Russian collection satellite (RED-1, LUCH/OLYMP 2 pattern) parks next to SKYNET 5B, circles closer over several days, gets inside one mile and jams its X-band uplink.

It needs to prove two things:

- Studio can show a realistic GEO rendezvous and proximity approach.
- An operator can task a sensor and see a real jamming effect live in Space Range Operator.



### Content

**Video scene list**


| Time      | On screen                                                                                                                                               | Said                                                                                                                |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| 0:00–0:30 | Studio: GEO push-in to SKYNET 5B at 25°E                                                                                                                | 5B carries UK and NATO secure comms. An attack on it is an attack on Alliance command and control                   |
| 0:30–1:15 | Studio: RED-1 parked 150 km east, then 60 km, turns a sensor toward 5B. Day and range overlay                                                           | Day 1 to 2: it stops, listens, closes and turns toward 5B. Intent is still ambiguous                                |
| 1:15–2:15 | Studio: RED-1 circling 5B in shrinking loops, plus a range-versus-day chart                                                                             | Days 3 to 5: it circles once a day, tightening. Fused sensors confirm a proximity operation                         |
| 2:15–3:05 | Operator: Blue inspector points its camera at RED-1, captures and downlinks. Studio exterior shot                                                       | Day 5: a Blue inspector is tasked and images the intruder                                                           |
| 3:05–4:15 | Studio: RED-1 inside a 1-mile sphere, antenna slews onto 5B. Operator: jammer starts, 5B's link degrades, Blue changes frequency, Red follows. End card | Days 6 to 7: inside one mile, then X-band jamming. Attributed to a satellite one mile away. What would you do next? |


**Scenarios**

- **Data:** Clint's script and timeline (in `documents/`). SKYNET 5B slot from the public catalogue (NORAD 32294). Everything else is illustrative.
- **Assets:**
  - SKYNET 5B, Blue team.
  - RED-1, Red team, with an imager and a jammer.
  - Blue inspector, Blue team, with a camera and a laser ranger.
- **Demo:** Staged GEO states, one per beat. Live Operator tasking in scenes 4 and 5.
- **Output format:**
  - Eight Space Range scenario JSON files, made by a generator script.
  - A range chart, as PNG frames.
  - Narration, filming notes and an edit checklist.
  - All in `space-range-scripts/scenarios/Videos/Skynet 5B RPO/`.



### Out of scope

- A playable 7-day wargame, or a single continuous 7-day simulation. Days are covered by cuts, and action shots stay at 10× sim speed or below.
- The NATO data flow (national release, AXE, NSpOC fusion, collection requests) and White cell injects (weather, outages, media, Council). These become narration only.
- Modelling ground telescopes, ground radars, the bistatic radar and MEO sensors, and detection latency.
- Simulated jamming numbers (+3 dB / +12 dB, 70% of links lost). These go on screen as illustrative text.
- New Studio features: a new GEO comsat mesh, sight-line rendering, a camera that follows 5B's frame. If they aren't already available, the edit uses a chart or overlay instead.
- Real names for Blue sensors. They stay generic. The close approach and the jamming are labelled as notional.

---



# 2️⃣ SME

**Name / date: OK as written?**
Yes / Changes below

---



# 3️⃣ Developer

**Name / date:**
**Released product only?** *[confirm]* The plan uses existing features only (staged orbits, Guidance events, cameras, the jammer command, Operator). Not yet tested live in Studio. If the jammer's effect on 5B's link isn't visible in the released build, scene 5 needs a fallback.
**Estimate (with buffer):** *[suggest ~4 days]* 0.5 day live smoke test, 1 day scenario tuning, 1.5 days filming, 1 day edit support. Narration, filming notes and the chart are already drafted.
**Who would do it:**
**In / out after review:**

---



# 4️⃣ Decision

**Go / defer / no:**
**By (owner + PM) / date:**
**Due date:** *≥5 working days from this decision* **What product work this displaces:**