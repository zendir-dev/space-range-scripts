# SKYNET 5B RPO Scenario Script — 7-Day Wargame
Nov 10, 2026 · @Clint
## Scenario overview
Over seven days a Russian collection satellite closes from 405 km to under 1 mile of SKYNET 5B, then jams its X-band payload at D7 0214Z. NATO never loses custody, but each sensor type sees a different part of the picture, and attribution of the jamming depends on fusing them.
Training objective. Blue must maintain custody of two objects that become harder to separate each day, characterize intent from physical observables alone, and attribute an electromagnetic attack to a space-based source.
Why 5B matters to NATO. NATO owns no satellites and buys its satellite communications from national systems, the UK's among them. NATO's own description of space support puts secure satellite communications at the core of consultation, command and control. Jamming 5B is therefore an attack on an Alliance service, not only a UK asset.
Storyline in four phases.
- Survey (D1–D2). Red arrests its drift 150 km east of 5B, sits inside the uplink beams of 5B's ground terminals, and catalogues signals. It then tightens to 60 km.
- Circumnavigation (D3–D5). Red enters a natural-motion ellipse around 5B and shrinks it daily, collecting imagery from every aspect angle.
- Weapons engagement zone (D6). Red settles into an ellipse that stays wholly inside 1 statute mile (1.6 km).
- Jamming (D7). Short calibration bursts at 0214Z, sustained X-band uplink jamming from 0251Z.
Conventions. All times are Zulu, written as day and time (D3 0630Z). STARTEX is D1 0000Z; ENDEX is D7 1200Z. The scenario is date-agnostic but assumes northern winter, outside GEO eclipse season, so European sites have about 12 hours of darkness. Ranges are in km; the 1-mile threshold is 1.6 km.
Real versus notional.

| Element | Status |
|---|---|
| SKYNET 5B: NORAD 32294, GEO at 25°E, inclination about 5.2° | Real, from public catalogs |
| Red vehicle modeled on LUCH (OLYMP) 2, NORAD 55841 | Real spacecraft and real pattern of loitering near Western comsats |
| Red closing inside 20 km, and Red jamming | Notional. Public reporting puts real standoffs at tens of km, and no on-orbit jamming by this vehicle has been reported |
| Blue sensor names, locations and performance | Notional, sited where the viewing geometry to 25°E is valid |
| Burn sizes, magnitudes, detection latencies | Engineering estimates to seed the twin; regenerate from the simulation |

## Order of battle
Blue has eleven sensing sources against one Red vehicle; the design point is that no single source resolves the whole engagement.
Red

| Callsign | Description | Scenario capabilities |
|---|---|---|
| RED-1 | Russian GEO collection satellite modeled on LUCH (OLYMP) 2 | Wideband RF collection (UHF, X-band); electro-optical imager for close inspection; chemical and electric propulsion; notional X-band jammer |

Blue target

| Callsign | Description | Notes for modeling |
|---|---|---|
| SKYNET 5B | UK military communications satellite, 25°E | X-band and UHF payloads. Inclination about 5.2°, so it traces a daily north–south figure-eight of roughly ±3,800 km. RED-1 must fly in the same inclined plane to stay close |

Blue sensors

| Callsign | Type and location | Measures | Limits |
|---|---|---|---|
| GND-OPT-1 | Optical telescope, southern Iberia | Angles (1–2 arcsec), brightness | Dark 1900–0600Z; weather |
| GND-OPT-2 | Optical telescope, eastern Mediterranean | Angles, brightness, light curves | Dark 1615–0330Z; weather |
| GND-OPT-3 | Optical telescope, Horn of Africa | Angles, brightness | Dark 1600–0230Z; weather |
| GND-RDR-1 | Deep-space tracking radar, northern Norway | Range (tens of m), range-rate (cm/s) | Elevation only about 11°; a few tracks per day |
| GND-RDR-2 | Tracking radar, central Europe | Range, range-rate, radar cross-section | Elevation about 29°; long integration at GEO range; limited capacity |
| MEO-SDA-1/2/3 | Three optical payloads at 20,200 km, 55° inclination | Angles from changing geometry; no weather or daylight outage | Two passes each per day of 2–4 h; range 16,000–45,000 km; solar exclusion |
| GEO-HP-1 | Wide-field hosted payload on an allied comsat 3° east (2,200 km) | Continuous stare; about 5 arcsec, which is 50 m at that range | Views the pair nearly along-track, so along-track separation is foreshortened |
| GEO-SDA-1 | Near-GEO inspection satellite, starts 2.2° west and 40 km below the belt, drifting east 0.5°/day | Resolved imagery inside 100 km; relative navigation; notional RF detector | Arrives D5; propellant-limited |
| 5B-OPS | 5B operator telemetry and ground spectrum monitoring | Transponder noise floor, gain control, link margins, downlink spectrum | Sees effects, not the source |
| GND-RX-1 | Large receive antenna, north-west Europe, paired with GND-RDR-2 as a bistatic radar | Bistatic range and Doppler on both objects; better sensitivity at GEO | Needs both sites scheduled together; available from D3 |
| COM-OPT | Commercial optical tracking network under NATO contract | Angles and brightness; unclassified and releasable to all Allies | Same darkness and weather limits as other ground optical |

Blue command and reporting. NATO Space Operations Centre (NSpOC) fuses and reports; UK Space Operations Centre (UK SpOC) owns the 5B relationship and national decisions.
White cell. Exercise control, Red adjudication, weather and outage injects, higher-headquarters and media role-players.
## NATO space domain awareness architecture
NATO owns no satellites or space sensors, so every observation in this scenario is a national or commercial contribution that a nation chose to release, fused at the NATO Space Operations Centre in Ramstein. That adds two things to the engagement: release delay on each feed, and requests instead of tasking.

| Element | What it is | Role in this scenario |
|---|---|---|
| NATO Space Operations Centre (NSpOC) | At Allied Air Command, Ramstein, under the Combined Force Space Component Command (CFSpCC) | Fuses allied data into the recognized space picture; issues B-07, B-29 and B-38; sends collection requests to nations |
| National space operations centres | UK SpOC and its counterparts in other Allies | Own every Blue sensor; decide what is released and when |
| Allied Exchange Environment (AXE) | NATO space data lake, reported as modeled on the US Unified Data Library | Where released observations land for NSpOC and other Allies |
| Common data standards | The SCI-311 experiment exchanged data using CCSDS formats; an earlier study (SCI-279) found no NATO standard for describing space objects or events | Twin outputs tracking and orbit messages in CCSDS form |
| Strategic Space Situational Awareness System (3SAS) | Launched June 2021 with Luxembourg funding | NSpOC's tool for displaying and analyzing the picture |
| Commercial data | NATO Commercial Space Strategy, 2025 | Commercial tracking network (COM-OPT) supplies unclassified tracks releasable to all Allies |
| APSS and the Aquila constellation | Virtual constellation of national and commercial Earth-surveillance satellites; 19 Allies, over USD 1 billion; includes a Planet Labs data contract from August 2024 | On D7, images Red ground sites to help rule out a terrestrial jammer |
| North Atlantic Council | Allies stated in 2021 that attacks to, from or within space could lead to Article 5, decided case by case | Receives the D7 brief |

How an observation reaches a decision.
- A national or commercial sensor collects.
- The owner's national centre processes it and decides releasability.
- Released data posts to AXE in a common format.
- NSpOC fuses it into the recognized space picture and issues alerts.
- NSpOC sends collection requests back to nations, which accept or decline.
- CFSpCC advises Allied Air Command and SHAPE; SHAPE informs the North Atlantic Council.
What NATO research adds to the sensor design.
- Geometric diversity is the point of sharing. The SCI-311 group (formed April 2018) pooled 31 ground sensors from 6 nations and 9 processing systems from 4 nations, and reported gains in observability and timeliness. The scenario's ground sites are spread across 47° of longitude for the same reason.
- Bistatic radar for GEO. STO radar work (SET-293) raised sensitivity at GEO by pairing a transmitting radar with separate receivers. The scenario adds GND-RX-1, a large receive antenna paired with GND-RDR-2, to separate closely spaced objects.
- Sharing is limited by national sensitivity. SCI-279 named this as a main obstacle and judged interference data easier to share than intelligence. The scenario scripts a withheld feed on D3 and a sanitized imagery release on D5.
Parameters to add in the twin. A release delay per sensor (suggest 15 minutes for automated allied feeds, 4 hours for GEO-SDA-1 imagery), a classification tier per product, and an accept or decline outcome for each collection request.
What NATO's stated space policy means for Blue's options. These points come from NATO's public page on its approach to space.

| Policy point | Consequence in the scenario |
|---|---|
| NATO has no intention to put weapons in space, and its approach stays in line with international law | Blue has no on-orbit strike option. Responses are detection, attribution, resilience, diplomacy and exposure |
| The 2022 Strategic Concept commits Allies to prevent, detect, counter and respond to threats, and to boost resilience | Use these four verbs to grade Blue in the hot wash. Traffic offload on D7 is the resilience action |
| Attacks to, from or within space could be as harmful as a conventional attack and could lead to Article 5, decided case by case | The D7 Council inject has no automatic answer. Evidence quality and releasability drive it |
| NSpOC is the single point that reaches national space entities, so commanders get data and services faster | All collection requests and reports route through NSpOC, not sensor to sensor |
| Shared understanding of threats is a line of effort, with 3SAS built to show space events and their effects across all domains | NSpOC reports state mission impact on land, air and maritime users, not only orbital facts |
| STARLIFT explores moving pre-positioned spare spacecraft and buying commercial data in a crisis | Blue option on D6: surge commercial tracking data and ask nations for spare capacity |
| HALO (2026, eight Allies) aims to network nationally owned military satellites | The MEO and GEO sensing satellites can be presented as nationally owned nodes linked this way |
| The Commercial Space Strategy makes commercial services available in peacetime, crisis and conflict | Commercial tracks stay available through D7 and carry the public narrative |
| Allies call for responsible behaviour in space and work with the EU and UN | Blue's public line frames the approach inside 1 mile as irresponsible behaviour before any jamming occurs |
| Russia and China are named as having tested counter-space technologies; Russia's November 2021 anti-satellite test is cited | Use in the D-1 road-to-crisis brief as strategic context |
| The 2024 Washington Summit agreed to speed up space in planning, exercises and multi-domain operations | Justifies the scenario as a training product and suggests the Space Centre of Excellence in Toulouse as an audience |

## Orbital geometry and phase design
RED-1 closes in eight steps from 405 km to a 0.7 × 1.4 km ellipse, spending roughly 4 m/s in total. Each step is small enough to look routine and large enough for at least one Blue sensor to detect.

| Step | Time | RED-1 position relative to 5B | Burn (approx.) | Max separation seen from the ground |
|---|---|---|---|---|
| 0 | D1 0000Z | 405 km east (0.55°), drifting west 0.5°/day, already co-planar | None | 0.62° |
| 1 | D1 1635Z | Holds 150 km east (0.20°) | 1.4 m/s drift arrest | 0.23° |
| 2 | D2 0200Z to 2000Z | Drifts in, holds 60 km east (0.08°) | 0.46 m/s start, 0.46 m/s stop | 330 arcsec |
| 3 | D3 0600Z | Ellipse around 5B, 10 km radial × 20 km along-track | 0.5 m/s start, 0.6 m/s insertion at 1820Z | 110 arcsec |
| 4 | D4 0800Z | Ellipse 5 × 10 km | 0.35 m/s | 55 arcsec |
| 5 | D5 0700Z | Ellipse 2.5 × 5 km, plus 1 km cross-track offset | 0.2 m/s | 27 arcsec |
| 6 | D6 1200Z | Ellipse 1.8 × 3.6 km | 0.06 m/s | 19 arcsec |
| 7 | D6 2105Z | Ellipse 0.7 × 1.4 km, wholly inside 1.6 km | 0.08 m/s | 8 arcsec |
| 8 | D7 0214Z | Same ellipse; jamming begins | None | 8 arcsec |

How the ellipse works. Each ellipse is a natural-motion circumnavigation: a small eccentricity difference makes RED-1 circle 5B once per day with no further thrust. Along-track extent is twice the radial extent. RED-1 is below 5B near one point of the orbit, ahead six hours later, above after twelve, behind after eighteen.
Why the plane match matters. 5B's 5.2° inclination means RED-1 had to spend about 280 m/s matching planes before STARTEX. White briefs this as a road-to-crisis indicator: a deliberate, expensive commitment to this one target.
Why 150 km for the survey. A small tactical terminal's uplink beam is hundreds of km wide at GEO. At 150 km RED-1 sits inside those beams and receives the same uplinks 5B does.
Lighting. Local midnight at 25°E is 2220Z and local noon is 1020Z. Both objects are brightest to ground telescopes near 2220Z. RED-1's best imaging of 5B comes when the Sun is behind RED-1, which the ellipse provides once per day.
Rules of thumb for checking the twin. One degree of longitude at GEO is 736 km. A drift of 1°/day costs about 2.8 m/s. One arcsecond from the ground spans about 0.18 km at GEO.
## Red action timeline
RED-1 executes 20 events: signals first, imagery second, electronic attack last. Passive collection emits nothing, so the right-hand column says what, if anything, Blue could physically observe.

| ID | Time | Red action | Physically observable? |
|---|---|---|---|
| R-01 | D1 0000Z | Drifting west at 0.5°/day, 405 km east of 5B, in 5B's inclined plane | Yes: position and drift rate |
| R-02 | D1 1635Z | Drift-arrest burn, 1.4 m/s. Holds 150 km east | Yes: drift stops |
| R-03 | D1 1700Z | Begins wideband RF survey of 5B uplinks and downlinks, UHF then X-band. Builds a carrier catalogue | No. Only a steady, Earth-pointed attitude |
| R-04 | D2 0200Z | Burn 0.46 m/s to drift toward 5B | Yes |
| R-05 | D2 0200Z to 2000Z | Collects while closing; measures how received power changes with range to map 5B's antenna patterns | No |
| R-06 | D2 2000Z | Arrest burn 0.46 m/s. Holds 60 km east | Yes |
| R-07 | D2 2130Z | Slews imager toward 5B for first long-range images | Yes: brightness step of about 0.6 magnitude |
| R-08 | D3 0600Z | Burn 0.5 m/s toward 5B | Yes |
| R-09 | D3 1820Z | Insertion burn 0.6 m/s into 10 × 20 km ellipse | Yes, but the ellipse takes about 12 h of tracking to recognise |
| R-10 | D3 1820Z to D4 0800Z | First full circumnavigation. Images 5B's Earth deck, antennas and solar arrays from all sides | Partly: periodic brightness changes as RED-1 keeps pointing at 5B |
| R-11 | D4 0800Z | Burn 0.35 m/s. Ellipse shrinks to 5 × 10 km | Yes |
| R-12 | D4, all day | Does not respond to Blue safety-of-flight message | No |
| R-13 | D5 0700Z | Burn 0.2 m/s. Ellipse 2.5 × 5 km with 1 km cross-track offset so the paths never intersect | Yes, mainly by radar and space-based sensors |
| R-14 | D5 1000Z | Detects GEO-SDA-1 passing 40 km below. Continues unchanged | No |
| R-15 | D6 1200Z | Burn 0.06 m/s. Ellipse 1.8 × 3.6 km | Marginal: radar range-rate and GEO-SDA-1 only |
| R-16 | D6 2105Z | Burn 0.08 m/s. Ellipse 0.7 × 1.4 km. Now permanently inside 1 mile | Marginal: GEO-SDA-1 and GEO-HP-1 |
| R-17 | D7 0205Z | Slews transmit antenna onto 5B | Yes: attitude change in GEO-SDA-1 imagery and a brightness step |
| R-18 | D7 0214Z to 0236Z | Three X-band jamming bursts of 2–4 minutes to calibrate against 5B's response | Yes: effects on 5B |
| R-19 | D7 0251Z | Sustained wideband noise jamming of 5B's X-band uplink | Yes |
| R-20 | D7 0640Z | Follows Blue's frequency changes within 5B's X-band | Yes |

RED-1 holds the 0.7 × 1.4 km ellipse and continues jamming to ENDEX.
## Blue action timeline
Blue detects every Red maneuver, with latency growing from about 15 minutes on D1 to about 90 minutes on D6 as the burns shrink. Each row names the sensor, what it measured, and the product that resulted.

| ID | Time | Sensor or actor | Observable | Blue product or action |
|---|---|---|---|---|
| B-01 | D1 0010Z | GEO-HP-1 | Tracks RED-1 405 km east of 5B, closing 370 km/day | Routine custody |
| B-02 | D1 0200Z to 0500Z | GND-OPT-1, GND-OPT-2 | Two angle tracks each. 5B magnitude 11.2, RED-1 magnitude 13.0, both steady | Orbit update |
| B-02a | D1 0300Z | National centres, AXE | Sensor owners release tracks to the allied data lake in a common format; NSpOC ingests them | Recognized space picture updated |
| B-03 | D1 0600Z | NSpOC | Screening predicts RED-1 passes 5B within 50 km near D2 0300Z if drift continues | Close-approach notification to UK SpOC |
| B-04 | D1 1650Z | GEO-HP-1 | RED-1 departs predicted track; 2.5 km off within 30 minutes | Maneuver alert at 1710Z |
| B-05 | D1 1815Z | GND-RDR-2 | Range-rate shows no relative drift. RED-1 fixed 150 km east | Maneuver confirmed; new orbit |
| B-06 | D1 1900Z to 2300Z | GND-OPT-2, GND-OPT-3 | Pair 0.23° apart. RED-1 light curve flat, so three-axis stable and Earth-pointed | Characterization note |
| B-07 | D1 2330Z | NSpOC | Deliberate stop next to a military satellite | Initial RPO indications report. Pair raised to top tracking priority |
| B-07a | D1 2345Z | NSpOC | Sends collection requests for the pair to nations. NATO can request but not task national sensors | Five nations accept within 3 hours |
| B-08 | D2 0100Z | 5B-OPS | Records baseline spectrum of every transponder | Reference for later interference comparison |
| B-09 | D2 0240Z | GEO-HP-1 | Drift resumes toward 5B | Maneuver alert |
| B-10 | D2 0400Z to 0700Z | MEO-SDA-2 | Angle track in daylight for ground sites; confirms closing rate 120 km/day | Arrival predicted near D2 2000Z |
| B-11 | D2 2030Z | GEO-HP-1, GND-RDR-1 | Drift stops at 60 km | Maneuver alert |
| B-12 | D2 2200Z | GND-OPT-2 | Pair 330 arcsec apart. RED-1 brightens 0.6 magnitude in minutes, then steady | Attitude change assessed: sensor pointed at 5B |
| B-12a | D2 2215Z | COM-OPT | Commercial network delivers independent tracks and brightness, unclassified | Basis for a public statement that reveals no national sensor |
| B-13 | D2 2300Z | UK SpOC | Reviews 5B emission control; moves most sensitive users to other satellites | National decision |
| B-14 | D3 0630Z | GEO-HP-1 | Drift resumes | Maneuver alert |
| B-15 | D3 1000Z | NSpOC | Retasks GEO-SDA-1 to arrive under the pair on D5 | Tasking order |
| B-16 | D3 1850Z | GND-RDR-2 | Second burn detected as RED-1 reaches 5B's position; radial motion appears | Maneuver alert |
| B-16a | D3 2000Z | GND-RDR-2 with GND-RX-1 | First bistatic collection: range and Doppler on both objects | Feeds the ellipse fit in B-17 |
| B-17 | D4 0600Z | NSpOC fusion | After 12 h of tracks from radar, GEO-HP-1 and MEO-SDA-1, relative motion fits a closed 10 × 20 km ellipse with a 24 h period | RPO confirmed: circumnavigation |
| B-18 | D4 0830Z | GEO-HP-1 | Ellipse shrinking | Maneuver alert; ellipse updated to 5 × 10 km by 2000Z |
| B-19 | D4 1100Z | UK SpOC | Sends safety-of-flight message through national channels | No reply |
| B-20 | D4 1400Z | UK SpOC, 5B-OPS | Considers moving 5B. Rejected: limited propellant, and RED-1 can follow | Decision recorded |
| B-21 | D4 1700Z to D5 0300Z | GND-RDR-1 | GND-OPT-2 clouded out. Radar ranges both objects; range difference tracks the radial component | Custody held through optical gap |
| B-22 | D5 0730Z | GND-RDR-1, GEO-HP-1 | Further shrink; cross-track offset appears in GEO-HP-1 data | Ellipse updated to 2.5 × 5 km |
| B-23 | D5 1000Z | GEO-SDA-1 | Passes 40 km below. First resolved images of RED-1: large deployed antenna toward Earth, second aperture tracking 5B | Imagery report |
| B-24 | D5 1030Z | GEO-SDA-1 | Burns to stop and holds 60 km west | Persistent close watch established |
| B-23a | D5 1400Z | Owner nation of GEO-SDA-1 | Releases a sanitized imagery report to NSpOC 4 hours after collection. Raw imagery stays national | NSpOC picture updated; release to all Allies limited to text |
| B-25 | D5 2240Z | GND-OPT-1 | When RED-1 is above or below 5B the pair is under 2 arcsec apart and blends into one image. Tracks swap identities | Cross-tag flagged and corrected using radar and GEO-HP-1 |
| B-25a | D5 2300Z | GND-RDR-2 with GND-RX-1 | Bistatic range and Doppler separate the pair while optical is blended | Cross-tag resolved from shared allied data alone |
| B-26 | D6 1330Z | GND-RDR-2, GEO-SDA-1 | Range-rate change of a few cm/s | Maneuver alert, 90 minutes after burn |
| B-27 | D6 2140Z | GEO-SDA-1 | Relative navigation shows RED-1 inside 1.6 km | Flash report |
| B-28 | D6 2230Z | GEO-HP-1, GND-RDR-1 | Independent confirmation: 0.7 × 1.4 km ellipse | Confirmed |
| B-29 | D6 2245Z | NSpOC | RED-1 permanently inside 1 mile of 5B | Proximity warning to nations |
| B-30 | D6 2300Z | UK SpOC, 5B-OPS | Pre-plans traffic offload to other Skynet satellites and commercial capacity; continuous payload monitoring | Contingency plan |
| B-29a | D6 2315Z | CFSpCC | Advises Allied Air Command and SHAPE; recognized space picture pushed to all Allies | Command chain informed |
| B-30a | D6 2330Z | NSpOC | Recommends a surge purchase of commercial tracking data and asks nations what spare satellite capacity could be repositioned | Resilience options ready before any interference |
| B-31 | D7 0207Z | GEO-SDA-1 | RED-1 attitude change; antenna now toward 5B | Alert |
| B-32 | D7 0214Z | 5B-OPS | X-band noise floor rises 3 dB for 2–4 minutes, three times | Anomaly logged; compared with D2 baseline |
| B-33 | D7 0251Z | 5B-OPS | Noise floor up 12 dB and sustained. Gain control compresses. User links drop | Interference declared |
| B-34 | D7 0255Z | Ground spectrum monitoring | Wideband noise re-radiated in 5B's downlink only. Neighboring satellites clean | Source is specific to 5B |
| B-34a | D7 0300Z | UK SpOC to NSpOC | Reports mission impact: NATO command-and-control links carried on 5B are degraded | Impact statement for land, air and maritime commanders |
| B-35 | D7 0300Z to 0345Z | NSpOC | Two-satellite geolocation finds no matching signal through any adjacent satellite, so no ground source in the shared footprint | Ground emitter ruled out |
| B-36 | D7 0305Z | GEO-SDA-1 | RF detector registers X-band energy from RED-1's direction | Direct evidence |
| B-36a | D7 0310Z | NSpOC | Requests APSS imagery of Red satellite-control sites and known ground jammers in 5B's footprint | Request accepted |
| B-37 | D7 0320Z | UK SpOC, 5B-OPS | Executes traffic offload | Priority users restored by 0400Z |
| B-38 | D7 0410Z | NSpOC | Fuses B-27, B-31, B-34, B-35, B-36 | Attribution report: space-based jamming by RED-1 |
| B-39 | D7 0700Z | 5B-OPS | Interference follows each frequency change within minutes | Responsive jammer assessed |
| B-39a | D7 0800Z | APSS (Aquila) | Imagery shows no ground jammer deployed in 5B's footprint | Corroborates B-35 |
| B-40 | D7 0900Z | NSpOC | Briefs North Atlantic Council staff | Decision brief |

## White cell timeline
White runs 18 control events: it sets the pre-scenario picture, degrades Blue sensors at the moments that stress fusion, and forces three decisions.

| ID | Time | White action | Purpose |
|---|---|---|---|
| W-01 | D-1 | Road-to-crisis brief: RED-1 left its previous slot three weeks ago, spent about 280 m/s matching 5B's inclined plane, and is drifting west toward 25°E | Sets intent indicators before STARTEX |
| W-02 | D1 0000Z | STARTEX. Releases initial orbits and sensor schedule | Start |
| W-03 | D1 1200Z | Intelligence inject: RED-1's history of parking near Western comsats for one to four months | Context for B-07 |
| W-04 | D2 0900Z | Open-source inject: a commercial tracking firm posts RED-1's approach publicly | Forces a public-affairs line |
| W-05 | D2 2300Z | Decision point 1. Prompts UK SpOC: restrict 5B traffic now, or accept collection? | Drives B-13 |
| W-05a | D3 0900Z to 2100Z | Releasability inject: the owner of GND-RDR-1 withholds its tracks on national-security grounds | Tests fusion with a missing national feed |
| W-06 | D3 1200Z | Outage inject: MEO-SDA-3 in solar exclusion for 5B's sector until D4 0000Z | Reduces out-of-plane geometry during ellipse fitting |
| W-07 | D4 1100Z | Adjudicates the safety-of-flight message: Red does not reply | Drives R-12 |
| W-08 | D4 1400Z | Decision point 2. Prompts: maneuver 5B away? Provides propellant and service-life cost | Drives B-20 |
| W-09 | D4 1700Z to D5 0300Z | Weather inject: GND-OPT-2 clouded out; GND-OPT-3 intermittent | Forces reliance on radar |
| W-10 | D5 0600Z to 1800Z | Outage inject: GND-RDR-2 down for maintenance | Leaves GND-RDR-1 as sole radar during the 2.5 × 5 km shrink |
| W-11 | D5 2240Z | Confirms the cross-tag to Blue only if Blue fails to catch it within 2 hours | Tests catalog discipline |
| W-12 | D6 0800Z | Media inject: press query on "Russian satellite shadowing UK military satellite" | Public-affairs response |
| W-13 | D6 2245Z | Higher-headquarters inject: request for options if RED-1 interferes | Drives B-30 |
| W-14 | D7 0251Z | Adjudicates jamming effect: 70% of X-band links lost, UHF unaffected | Drives B-33 |
| W-15 | D7 0320Z | Decision point 3. Prompts: offload traffic, and how to characterize the act to nations? | Drives B-37, B-38 |
| W-15a | D7 0900Z | Council inject: Allies ask whether the interference warrants consultation. Space attacks are judged case by case | Tests whether B-38 evidence is releasable and strong enough for a political decision |
| W-16 | D7 1200Z | ENDEX, then hot wash | End |

Hot-wash questions. Which sensor first showed intent rather than position? When did Blue have enough to call the 1-mile entry? What evidence in B-38 would hold up without GEO-SDA-1?
Grading frame. Score Blue against the four verbs in NATO's 2022 Strategic Concept: prevent (did restricting traffic on D2 limit what Red collected?), detect (latency per maneuver), counter (how fast were users restored on D7?), respond (was the attribution releasable to all Allies in time for the Council?).
## Combined master timeline
All 89 events in time order. IDs link back to the Red, Blue and White tables for detail.

| Time | Cell | ID | Event |
|---|---|---|---|
| D-1 | White | W-01 | Road-to-crisis brief: RED-1 has plane-matched 5B and is drifting toward 25°E |
| D1 0000Z | White | W-02 | STARTEX |
| D1 0000Z | Red | R-01 | RED-1 405 km east, drifting west 0.5°/day |
| D1 0010Z | Blue | B-01 | GEO-HP-1 holds custody of RED-1 |
| D1 0200Z | Blue | B-02 | Ground optical tracks; baseline brightness recorded |
| D1 0300Z | Blue | B-02a | National tracks released to AXE; NSpOC picture updated |
| D1 0600Z | Blue | B-03 | Close-approach notification issued |
| D1 1200Z | White | W-03 | Intelligence inject on RED-1 history |
| D1 1635Z | Red | R-02 | Drift-arrest burn; holds 150 km east |
| D1 1650Z | Blue | B-04 | GEO-HP-1 detects maneuver; alert 1710Z |
| D1 1700Z | Red | R-03 | RF survey of 5B signals begins |
| D1 1815Z | Blue | B-05 | Radar confirms RED-1 stationary at 150 km |
| D1 1900Z | Blue | B-06 | Optical: pair 0.23° apart; RED-1 stable and Earth-pointed |
| D1 2330Z | Blue | B-07 | Initial RPO indications report |
| D1 2345Z | Blue | B-07a | NSpOC collection requests to nations; five accept |
| D2 0100Z | Blue | B-08 | 5B baseline transponder spectrum recorded |
| D2 0200Z | Red | R-04 | Burn to close on 5B |
| D2 0200Z | Red | R-05 | Collects while closing; maps 5B antenna patterns |
| D2 0240Z | Blue | B-09 | GEO-HP-1 detects drift resumed |
| D2 0400Z | Blue | B-10 | MEO-SDA-2 daylight track; arrival predicted 2000Z |
| D2 0900Z | White | W-04 | Commercial tracker publishes the approach |
| D2 2000Z | Red | R-06 | Arrest burn; holds 60 km east |
| D2 2030Z | Blue | B-11 | Stop at 60 km detected |
| D2 2130Z | Red | R-07 | Imager slewed toward 5B |
| D2 2200Z | Blue | B-12 | Optical sees 0.6 magnitude brightening; attitude change assessed |
| D2 2215Z | Blue | B-12a | Commercial tracks delivered; unclassified basis for public line |
| D2 2300Z | White | W-05 | Decision point 1: restrict 5B traffic? |
| D2 2300Z | Blue | B-13 | UK SpOC moves most sensitive users off 5B |
| D3 0600Z | Red | R-08 | Burn toward 5B |
| D3 0630Z | Blue | B-14 | Maneuver alert |
| D3 0900Z | White | W-05a | GND-RDR-1 tracks withheld by owner nation until 2100Z |
| D3 1000Z | Blue | B-15 | GEO-SDA-1 retasked to arrive D5 |
| D3 1200Z | White | W-06 | MEO-SDA-3 solar exclusion until D4 0000Z |
| D3 1820Z | Red | R-09 | Insertion into 10 × 20 km ellipse |
| D3 1820Z | Red | R-10 | First circumnavigation; imagery of 5B from all sides |
| D3 1850Z | Blue | B-16 | Radar detects insertion burn |
| D3 2000Z | Blue | B-16a | First bistatic radar collection on the pair |
| D4 0600Z | Blue | B-17 | Fusion fits closed ellipse: RPO confirmed |
| D4 0800Z | Red | R-11 | Ellipse shrinks to 5 × 10 km |
| D4 0830Z | Blue | B-18 | Shrink detected |
| D4 1100Z | Blue | B-19 | Safety-of-flight message sent |
| D4 1100Z | White | W-07 | Adjudication: no Red reply |
| D4 1100Z | Red | R-12 | No response |
| D4 1400Z | White | W-08 | Decision point 2: maneuver 5B? |
| D4 1400Z | Blue | B-20 | Maneuver rejected |
| D4 1700Z | White | W-09 | Weather: GND-OPT-2 out to D5 0300Z |
| D4 1700Z | Blue | B-21 | Radar holds custody through optical gap |
| D5 0600Z | White | W-10 | GND-RDR-2 down to 1800Z |
| D5 0700Z | Red | R-13 | Ellipse 2.5 × 5 km with cross-track offset |
| D5 0730Z | Blue | B-22 | Shrink and cross-track offset detected |
| D5 1000Z | Blue | B-23 | GEO-SDA-1 passes 40 km below; first resolved imagery of RED-1 |
| D5 1000Z | Red | R-14 | RED-1 detects GEO-SDA-1; continues |
| D5 1030Z | Blue | B-24 | GEO-SDA-1 holds 60 km west |
| D5 1400Z | Blue | B-23a | Sanitized GEO-SDA-1 imagery report released to NSpOC |
| D5 2240Z | Blue | B-25 | Ground optical blend; cross-tag flagged and corrected |
| D5 2240Z | White | W-11 | Cross-tag backstop if Blue misses it |
| D5 2300Z | Blue | B-25a | Bistatic radar separates the blended pair |
| D6 0800Z | White | W-12 | Media query |
| D6 1200Z | Red | R-15 | Ellipse 1.8 × 3.6 km |
| D6 1330Z | Blue | B-26 | Maneuver alert, 90 minutes late |
| D6 2105Z | Red | R-16 | Ellipse 0.7 × 1.4 km: inside 1 mile |
| D6 2140Z | Blue | B-27 | GEO-SDA-1 flash report: inside 1.6 km |
| D6 2230Z | Blue | B-28 | Independent confirmation |
| D6 2245Z | Blue | B-29 | Proximity warning to nations |
| D6 2245Z | White | W-13 | Higher headquarters requests options |
| D6 2300Z | Blue | B-30 | Traffic offload pre-planned |
| D6 2315Z | Blue | B-29a | CFSpCC advises Allied Air Command and SHAPE |
| D6 2330Z | Blue | B-30a | NSpOC recommends commercial data surge and spare capacity check |
| D7 0205Z | Red | R-17 | Transmit antenna slewed onto 5B |
| D7 0207Z | Blue | B-31 | GEO-SDA-1 sees attitude change |
| D7 0214Z | Red | R-18 | Three calibration jamming bursts to 0236Z |
| D7 0214Z | Blue | B-32 | 5B noise floor up 3 dB in bursts |
| D7 0251Z | Red | R-19 | Sustained X-band uplink jamming |
| D7 0251Z | Blue | B-33 | Noise floor up 12 dB; interference declared |
| D7 0251Z | White | W-14 | Adjudication: 70% of X-band links lost |
| D7 0255Z | Blue | B-34 | Interference in 5B downlink only |
| D7 0300Z | Blue | B-34a | Mission impact on NATO command-and-control links reported |
| D7 0300Z | Blue | B-35 | Geolocation rules out ground emitter by 0345Z |
| D7 0305Z | Blue | B-36 | GEO-SDA-1 detects X-band energy from RED-1 |
| D7 0310Z | Blue | B-36a | APSS imagery of Red ground sites requested |
| D7 0320Z | White | W-15 | Decision point 3: offload and characterization |
| D7 0320Z | Blue | B-37 | Traffic offload; priority users restored by 0400Z |
| D7 0410Z | Blue | B-38 | Attribution report |
| D7 0640Z | Red | R-20 | Jammer follows Blue frequency changes |
| D7 0700Z | Blue | B-39 | Responsive jammer assessed |
| D7 0800Z | Blue | B-39a | APSS imagery shows no ground jammer |
| D7 0900Z | Blue | B-40 | North Atlantic Council staff briefed |
| D7 0900Z | White | W-15a | Council inject: does this warrant consultation? |
| D7 1200Z | White | W-16 | ENDEX and hot wash |

## Blue observables matrix
Ground optical carries the first two days, radar and space-based sensors carry the close phase, and only operator telemetry sees the attack itself. Use this table to script what each sensor feed should show in the twin.

| Sensor | Survey, 150–60 km (D1–D2) | Circumnavigation, 20–2.5 km (D3–D5) | Inside 1 mile (D6) | Jamming (D7) |
|---|---|---|---|---|
| Ground optical | Two clean tracks, 0.23° then 330 arcsec apart. Brightness baseline. Attitude change seen as a brightness step | Separation swings daily between about 110 and under 10 arcsec. Periodic brightness pattern from RED-1's tracking attitude | Under 8 arcsec at best, blended twice a day. One combined light curve. Cross-tag risk high | Brightness step at 0205Z if dark and resolved. No direct view of jamming |
| Ground radar | Range and range-rate confirm each start and stop within 1–2 h | Range difference between the objects gives the radial component directly; shows the 24 h oscillation | Only ground source that separates the pair when RED-1 is above or below 5B. Detects cm/s burns with delay | Confirms RED-1 has not moved; no RF insight at X-band unless tasked as a passive receiver |
| MEO optical | Daylight and bad-weather gap filler; second viewing angle improves orbit accuracy | Changing geometry exposes the out-of-plane offset on D5 | Resolves the pair on most passes | Geometry support to attribution |
| GEO-HP-1 hosted payload | Fastest maneuver detection, 15–30 minutes | Measures radial and cross-track motion to about 50 m; weak on along-track | Confirms 0.7 × 1.4 km ellipse | Continuous custody |
| GEO-SDA-1 inspector | Not in range | Arrives D5 1000Z. Resolved imagery of RED-1's antennas and apertures | Relative navigation to tens of meters; first to call the 1-mile entry | Sees antenna slew at 0207Z; RF detector registers emission at 0305Z |
| 5B operator telemetry | Baseline spectrum on D2 | No change | No change; continuous watch | Noise floor +3 dB bursts, then +12 dB sustained; gain compression; link loss |
| Ground spectrum monitoring | Baseline | No change | No change | Noise re-radiated in 5B's downlink only; geolocation finds no ground source |
| Bistatic radar (GND-RDR-2 with GND-RX-1) | Not yet scheduled | From D3: range and Doppler on both objects with better sensitivity than either radar alone | Separates the pair in range and Doppler regardless of lighting or blend | Confirms geometry unchanged |
| Commercial optical (COM-OPT) | Independent unclassified tracks and brightness; supports public statements | Adds sites and nights; same blend limits as national optical | Blended | Unclassified proof that RED-1 was alongside 5B |

Three fusion effects to model.
- Complementary geometry. Ground sites measure along-track and north–south separation well and radial separation poorly. GEO-HP-1, looking along the belt, is the reverse. Radar adds range. Together they close the ellipse.
- Latency grows as burns shrink. 1.4 m/s is caught in 15 minutes; 0.06 m/s takes 90 minutes and needs radar or GEO-SDA-1.
- Attribution is by elimination plus one direct observation. Effects on 5B, clean neighbors, no ground emitter, RED-1 inside 1 mile with its antenna turned, and one RF detection from GEO-SDA-1.
## 90-second video script
Eight shots, about 170 words of narration, which leaves room for pauses at a normal read of 150 words per minute. Every shot can be captured directly from the twin.

| Timecode | Visual | On-screen text | Narration |
|---|---|---|---|
| 0:00–0:08 | Earth from GEO. Belt drawn as a thin ring. Push in to 5B over 25°E | SKYNET 5B · 25°E · 35,786 km | "Geostationary orbit, 25 degrees east. SKYNET 5B carries secure communications for UK and NATO forces." |
| 0:08–0:18 | RED-1 drifts in from the east and stops. Faint receive cones from ground terminals wash over both satellites. GEO-HP-1 sight line flashes | DAY 1 · 150 km · Maneuver detected in 15 min | "Day one. A Russian collection satellite stops 150 kilometers away and starts listening. A NATO sensor in orbit catches the maneuver in fifteen minutes." |
| 0:18–0:28 | RED-1 closes and rotates toward 5B. Cut to ground telescope frame: two dots, one brightens | DAY 2 · 60 km | "Day two. It closes to 60 kilometers and turns a camera toward 5B. Ground telescopes see it brighten." |
| 0:28–0:42 | Switch to 5B-centered view. RED-1 traces an ellipse that shrinks: 20, 10, 5 km. Sight lines from radar, MEO and GEO-HP-1 converge | DAYS 3–4 · Circumnavigation confirmed | "Days three and four. It begins circling 5B once a day, tightening each orbit. Radar, MEO satellites and a GEO payload each see part of the motion. Fused at NATO's Space Operations Centre, they show a closed ellipse." |
| 0:42–0:54 | GEO-SDA-1 passes beneath; inset shows a resolved image of RED-1. Cut to telescope frame: two dots merge into one | DAY 5 · 2.5 km · Tracks merging | "Day five. A NATO inspection satellite arrives and images the intruder. From the ground, the two objects now blur into one." |
| 0:54–1:06 | Red sphere of 1-mile radius appears around 5B. RED-1's ellipse contracts until it sits entirely inside | DAY 6 · 2105Z · INSIDE 1 MILE | "Day six, 2105 Zulu. The Russian satellite settles inside one mile: the weapons engagement zone." |
| 1:06–1:20 | RED-1 antenna swings to 5B. Beam strikes 5B. Split screen: spectrum display, noise floor jumps; link icons on the ground turn red | DAY 7 · 0214Z · X-BAND JAMMING | "Day seven, 0214. Its antenna turns. Noise floods 5B's X-band payload. Links drop. No ground source is found." |
| 1:20–1:30 | Pull back to full sensor web, every sight line on the pair. Fade to title | ATTRIBUTED 0410Z · Your move | "By 0410, NATO attributes the attack to a satellite one mile away. What would you do next?" |

Production notes.
- Exaggerate spacecraft size by about 1,000× in wide shots; at true scale both are invisible at 150 km.
- Use an Earth-fixed camera for shots 1–3 and a 5B-centered rotating frame for shots 4–7. The ellipse only reads as an ellipse in the rotating frame.
- Keep one color per cell throughout: red for RED-1, blue for NATO sight lines, white for labels.
- Run the day counter and range readout continuously in a corner so the closing distance is always visible.
## Digital twin build notes
Build the scenario from six initial states and the burn table in the geometry section; let the twin compute access windows, lighting and separations, then correct the scripted times to match.
Initial states at D1 0000Z

| Object | Semi-major axis | Inclination | Longitude | Notes |
|---|---|---|---|---|
| SKYNET 5B | 42,164 km | 5.2° | 25.00°E | Seed from the current public element set for NORAD 32294 |
| RED-1 | 42,203 km (39 km above GEO) | 5.2°, same node as 5B | 25.55°E | Westward drift 0.5°/day |
| GEO-HP-1 host | 42,164 km | 0° | 28.0°E | Range to the pair varies 2,200–4,400 km daily because 5B is inclined; angular precision 50–100 m |
| GEO-SDA-1 | 42,124 km (40 km below GEO) | 5.2°, same node as 5B | 22.8°E | Eastward drift 0.5°/day. Assumed already in the inclined plane; otherwise the D5 pass is a 280 m/s flyby |
| MEO-SDA-1/2/3 | 26,560 km | 55° | Three planes 120° apart | 12 h period |
| Ground sites | n/a | n/a | Iberia 37°N 4°W; eastern Med 35°N 33°E; Horn of Africa 11.5°N 43°E; Norway 70.4°N 31°E; central Europe 50.6°N 7°E | Minimum elevation 10° for radar, 20° for optical |

Modeling steps.
- Propagate 5B and RED-1 with the same force model so relative motion is clean. Work in a 5B-centered radial, along-track, cross-track frame.
- Enter burns as impulsive at the scripted times. Tune magnitude and direction until each ellipse matches the target dimensions; the listed values are starting estimates.
- For optical sensors, gate detections on site darkness, target sunlit, elevation, and a limiting magnitude (suggest 15 for ground, 14 for MEO, 15 for GEO-HP-1). Declare a blend when angular separation falls below 3 arcsec for ground sites.
- For radar, gate on elevation and a daily track budget (suggest four tracks per radar per day, rising to eight from D4).
- Generate maneuver alerts from residuals, not from the script: flag when observed position departs from prediction by more than three times sensor accuracy. Compare the resulting latency with the Blue timeline.
- Model jamming as an effect on 5B: noise-floor rise of 3 dB (bursts) and 12 dB (sustained) at the X-band transponder input, with link loss adjudicated by White. Jammer design parameters are not needed for training value.
Parameters worth exposing to the exercise controller. Start range, closure pace (compress to 3 days or stretch to 14), weather and outage toggles per sensor, GEO-SDA-1 available or not, and jamming onset time.
Open questions for you.
- ☐ Should Blue sensor names map to real national systems, or stay generic for releasability?
- ☐ Does the audience need a Blue response option beyond offloading traffic, such as maneuvering GEO-SDA-1 closer?
- ☐ Is the 1-mile zone a fixed sphere, or should it scale with RED-1's assessed capability?
## Realism notes and sources
The scenario extends real, publicly reported behavior by one step in range and one step in hostility. Facts below come from search extracts of the linked pages, not full-page reads.
- 5B's slot and orbit. Public catalogs list SKYNET 5B as NORAD 32294 at 25°E with inclination near 5.2°. Wikipedia, in-the-sky.org
- The Red vehicle exists. LUCH (OLYMP) 2, NORAD 55841, launched March 2023 and has parked beside Western comsats for months at a time. KeepTrack, Breaking Defense
- Scale of the real activity. Reporting in February 2026 says it has approached 17 European GEO satellites. Military.com
- Real standoff distances are larger. Tracking cited by SatNews has it lingering 20 to 200 km from targets, so the scripted D1–D3 ranges are realistic and D4 onward is notional escalation. SatNews
- Jamming is notional. A European intelligence official quoted in press coverage judged the real satellites unlikely to be able to jam on their own. LIGA.net
- Skynet has been a target before. The first Luch is reported to have operated near Skynet 4C. Kayhan Space
- Why close-in jamming is plausible in physics. At 1.5 km instead of 36,000 km a transmitter gains about 88 dB in path loss, enough to matter even through an antenna's sidelobes. This is a general link-budget point, not a claim about any real system.
NATO architecture sources.
- Structure, programmes and policy. NSpOC at Ramstein under CFSpCC, 3SAS, APSS and Aquila, reliance on Allies' assets, and the Article 5 statement. NATO's approach to space
- APSS commercial data. Planet Labs contract reported 19 August 2024. Privacy International
- SCI-311 experiment. The STO page would not open for me; figures come from its abstract as shown in search results. STO SCI-311
- Radar for space domain awareness. The STO lecture-series page would not open, so its content is not reflected here. The bistatic point comes from the SET-293 abstract in the STO 2024 book of abstracts. Lecture series page
- Data sharing limits and standards. STO SCI-279 executive summary
- AXE data lake. Breaking Defense