# AMOS 2026 · Course 7
# Presenter script — Amjed Ahmed Arifeen

**Deck:** `AMOS2026-ZendirSlides.pptx` (29 slides, final)  
**Session:** Resource-Constrained Sensor Scheduling for Space Domain Awareness  
**When:** 15 September 2026 · 13:00–17:00 HST · Maui  
**With:** Dr Brenton Smith (CTO, Co-Founder)

This is a speaking script, not slide copy. Do not read the bullets. Point at the visual, then say the line. If you only have time for one pass, learn the **one-liner** on each slide and the three questions on slide 15.

---

## How to use this

- **Bold** = say it.  
- *[italics]* = what you do, not what you say.  
- `BRENTON` / `AMJED` = suggested owner. Change the split if you agree otherwise.  
- Times assume the case-study block is about **18–22 minutes**. The rest of the afternoon is tutorial, live demo, and the MRX.  
- If you run long, **cut slides 8 and 13**. Keep 6, 7, 9, 10, 11, 15. Those are the argument.

**House rules for claims**

- Every published number is **study-specific**. Never say “greedy always fails.”  
- Do not cite AMOS papers or the course page as evidence. The deck’s sources are [1]–[6] on slide 29.  
- Do not ad-lib the 1.1-second TAP Lab figure as an operational SLA. It is a **reported demonstration**.

---

## Timing map (4 hours)

| Clock (HST) | Block | Slides | Owner |
|---|---|---|---|
| 13:00–13:12 | Open, presenters, Zendir | 1–4 | Both; Amjed opens |
| 13:12–13:35 | Case study | 5–15 | Amjed |
| 13:35–13:45 | Mission brief | 16–18 | Amjed |
| 13:45–14:10 | Operator tutorial | 19–23 | Amjed |
| 14:10–14:25 | Live demonstration | 24 | Brenton + Amjed |
| 14:25–14:35 | MRX kickoff | 25–26 | Both |
| 14:35–16:40 | Teams in the exercise | — | Circulate |
| 16:40–16:55 | Close / testimonials if needed | 27–28 | Brenton |
| 16:55–17:00 | References and thanks | 29 | Amjed |

If login takes longer than expected, **drop the live demo to five minutes** and get teams into VMRX. The exercise is the product.

---

## Slide 1 — Title
`AMJED` · 45 seconds

*[Walk on. Let the title sit. Do not start with “thanks for having us.”]*

**Good afternoon. This is Course 7: resource-constrained sensor scheduling for space domain awareness.**

**For the next four hours we are not going to debate whether a sensor can see an object. We are going to put you in a network that cannot see everything at once, and ask you to defend what you choose to observe next.**

**The vehicle for that is Orbital Detective: a scenario-based interactive workshop on Zendir’s operator platform.**

**I’m Amjed Ahmed Arifeen. I work in aerospace simulations at Zendir. With me is Dr Brenton Smith, our CTO and co-founder.**

*[Gesture to Brenton. Pause. Click.]*

---

## Slide 2 — Agenda
`AMJED` · 40 seconds

**Five beats.**

**First, two minutes on who Zendir is, so you know the environment you are about to sit in.**  
**Then a short case study on why greedy tasking is the default instinct, and why it is not the same thing as a defensible plan.**  
**Then the mission brief for Orbital Detective.**  
**Then we get you into the operator, show you the controls, and run a live demonstration.**  
**The rest of the afternoon is yours: a mission rehearsal exercise. We will not talk at you while you are flying.**

*[Click.]*

---

## Slide 3 — The presenters
`AMJED` then `BRENTON` · 90 seconds

**Two of us, one room.**

**Brenton built the company and the digital-twin stack. If you want architecture, physics fidelity, or why this is not a slideware simulator, that is him.**

*[Hand to Brenton.]*

`BRENTON`  
**I’m Brenton. I care that what you rehearse in here is the same physics and the same operations picture you would have on console. I’ll take the live demo later so you can see the environment before you log in.**

`AMJED`  
**I’m Amjed. I design the scenarios and the operator-facing side of the training. I will walk the case study and get you into the exercise.**

**If you only remember one thing from us before we start: we are not here to sell you an algorithm. We are here to put you in a fight for collection time.**

*[Click.]*

---

## Slide 4 — Re-imagine your mission
`BRENTON` preferred, else `AMJED` · 75 seconds

**Zendir is a true digital twin of the satellite, the constellation, and the operations infrastructure.**

**End-to-end means you do not rehearse a sensor in isolation. You rehearse the operator team, the spacecraft, the geometry, and the fact that two people will want the same aperture at the same second.**

**That is the environment Orbital Detective is built on. You will feel it in about twenty minutes.**

*[Do not unpack the partner logos unless asked. Click.]*

---

## Slide 5 — Agenda (Case study highlighted)
`AMJED` · 15 seconds

**Case study. Ten slides. I am going to make one argument, then hand you a mission that forces you to live it.**

*[Click.]*

---

## Slide 6 — Sensor capability is only half the mission
`AMJED` · 2 minutes

*[Let them read the subtitle. Then talk to the left panel.]*

**Most SDA conversations start with aperture, SNR, and whether the object is in the field of view. That is necessary. It is not the mission.**

**The operational question is not ‘can we observe it?’ It is ‘what should this network observe next, and what are we willing to defer?’**

*[Left column, three beats.]*

**Demand: you have more tasks than time. Launch processing, maneuver follow-up, proximity, debris, catalog maintenance, orbit determination. They do not queue politely.**

**Constraint: every collect has a cost. Dwell, slew, stabilization, geometry, illumination, latency, weather, precision. Feasibility is not a yes or no. It is a budget.**

**Consequence: a miss is not a missed photo. Delayed reacquisition grows uncertainty, weakens custody, and can create operational surprise.**

*[Right side. Point at the six chips, then the “1”.]*

**Six demands. One usable window per sensor, per pass. Five of those six wait.**

**So every schedule is a sequence of deliberate deferrals. If you cannot defend the deferral, you do not have a plan. You have a queue that got lucky.**

*[Click.]*

---

## Slide 7 — The default instinct: pick the best task now
`AMJED` · 2 minutes

**This is how most teams actually schedule when the room gets loud.**

*[Walk the chevrons left to right.]*

**Score every feasible task. Take the highest score now. Commit the sensor. Repeat.**

*[Point at the loop-back arrow.]*

**No lookahead. No backtracking. The loop just repeats.**

**Teams default to it because it is simple and responsive. When the objective is well designed and you have to decide in seconds, greedy is a legitimate baseline. I want that on the record, because I am not here to sneer at operators.**

*[Right card.]*

**Where it quietly fails: local gain is not network value. A one-pass choice can ignore a future visibility, bottleneck the only sensor that could have done the hard job, and push the cost of delay onto a target that will not wait.**

**Greedy is not automatically poor. Performance depends on the objective, the constraints, the lookahead you allow, and whether you are allowed to replan.**

**The failure mode is not ‘computers are dumb.’ The failure mode is ‘the score in front of you is not the mission.’**

*[Click.]*

---

## Slide 8 — Myopic choices can win now and lose the sequence
`AMJED` · 2 minutes · **cut if running late**

**I am going to put numbers on that. These are published results, not Zendir marketing. They are also not a universal ranking of schedulers. Read them as evidence of a failure mode, not as a vendor bake-off.**

*[Left card.]*

**Ground optical, one simulated GEO night. 512 visible objects. Greedy held 496. An ant-colony allocation held 508. Twelve more objects. Bought with materially more computation. The trade is real. It is not free.**

*[Right card.]*

**Space-based sensor, published LEO test case. Cumulative mutual information: greedy 173.92, receding-horizon 188.71. About eight and a half percent more information because they planned across a horizon instead of one step at a time.**

*[Bottom bar. Slow down.]*

**One more uncomfortable fact. A peer-reviewed Space Surveillance Network allocation study reported that its SP Tasker baseline did not even include object priority.**

**If your baseline does not model priority, it cannot fail at priority. It simply never asked the question you are about to be graded on this afternoon.**

*[Click.]*

---

## Slide 9 — Why ‘best available’ can become mission-worst
`AMJED` · 2 minutes · **do not cut**

*[This is the slide you teach from. Stand still.]*

**Forget the papers for a second. Look at the ribbon.**

**Two sensors. Six windows. Three jobs. One of those jobs is inflexible: it only works on Sensor B in W5.**

**Greedy row. Flexible work takes Sensor B early because it is available and it scores. Baseline sweep takes Sensor A. When the inflexible task arrives, it is blocked. The first feasible resource looked efficient. Then you found out it had no substitute.**

**Constraint-aware row. Flexible work goes to Sensor A, because it can. Baseline still on A. Sensor B is sitting there for the thing that cannot go anywhere else. The scarce pairing is protected.**

**That dashed box on the greedy row is the whole course.**

**Visibility, mode, slew, or timing can make one sensor-window pairing uniquely valuable. The moment you spend it on work that had alternatives, you cannot buy it back.**

**This afternoon, some of you will do the greedy row without noticing. That is the point of the exercise.**

*[Click.]*

---

## Slide 10 — One network. Five competing truths.
`AMJED` · 90 seconds

**This is Orbital Detective.**

**You share two spacecraft: one LEO, one GEO. Five sub-missions run in parallel as objects come into view.**

*[Tap each row, do not recite the blurbs in full.]*

**Constellation analysis. Debris triage. A friendly approach in the GEO belt. A high-priority intercept with a window that will not return. Orbit determination before the state grows legs.**

**Your only evidence is four sensors: CCD, optical camera, radar, laser ranging.**

**No telemetry. No radio identity. Every conclusion your team defends comes from what you chose to observe.**

**Five truths. Two buses. That is not a puzzle with a hidden right answer. It is a custody problem with opportunity cost.**

*[Click.]*

---

## Slide 11 — Priority is a structured argument
`AMJED` · 2 minutes

**If I leave you with a scoring rubric, you will game the rubric. I am not going to do that.**

**A score is useful only when you can explain three things: what raised it, what constrained it, and what you displaced.**

*[Left column.]*

**Mission: urgency and consequence. What happens if you wait, and which outcome is at risk?**

**State and value: custody, uncertainty, information. Is knowledge decaying, and will the next collect actually change the decision?**

**Access and cost: feasibility, scarcity, opportunity cost. How rare is this pairing, and which baseline task just got deferred?**

*[Matrix. Point at TASK NOW, then around the clock.]*

**High consequence, no alternative: you task now, and you had better be able to defend it afterwards.**

**High consequence, many alternatives: schedule it with a deadline. Commit early enough that a later window can still recover it.**

**Lower consequence, no alternative: reserve the window. Cheap to protect now. Impossible to buy back later. That is the Sensor B story from the last slide.**

**Lower consequence, many alternatives: automate the baseline. Let the routine sweep eat it. Keep the humans for the fights that do not have substitutes.**

**You do not need to memorise the quadrants. You need to leave this room able to put a task in one of them out loud.**

*[Click.]*

---

## Slide 12 — Move from a queue to a closed-loop plan
`AMJED` · 90 seconds

**A queue looks like professionalism. Issue the task. Assume it happens. Move on.**

**The plan dies the moment the task is sent.**

*[Circle.]*

**Closed loop is three verbs.**

**Cue. Launch, maneuver, proximity, a failed collect, an outage. Something in the world changed the need.**

**Decide and execute. Balance priority, uncertainty, access, dwell, slew, and the coverage you just displaced.**

**Learn and replan. Use the measurement, the confidence, and the execution gap to retask the next window.**

**If your team in Orbital Detective only fills the schedule at the start and never revisits it, you are running the queue. We will be able to see it in the score.**

*[Click.]*

---

## Slide 13 — Events must become defensible collection decisions
`AMJED` · 75 seconds · **cut if running late**

**Why does this matter outside a workshop?**

**Public TAP Lab material ties threat-driven questions to cueing and tasking. Space Systems Command has described scenario-driven integration in a shared sandbox. I am not going to oversell that as your CONOPS.**

**One reported demonstration, Leidos, IFT-4: from launch detection to a tasking message on the Unified Data Library in 1.1 seconds.**

**That is a demonstration number. It is not a promise that your network will do that on Tuesday.**

**What I want you to take is the chain, not the stopwatch.**

**Detect the event. That is entry criteria, not understanding.**  
**Turn the need into a specific, feasible collection request.**  
**Then exercise the whole chain in a sandbox until the handoff is boring.**

**That last step is why you are in this room. Algorithms can be fast. Teams still have to mean it.**

*[Do not use the leftover insurance / operator-licence notes in the file. They are from another talk.]*

*[Click.]*

---

## Slide 14 — The scheduler is technical. Prioritization is socio-technical.
`AMJED` · 90 seconds

**Split the problem in half or you will argue past each other all afternoon.**

**The scheduler settles the technical questions. Which sensor takes which window. Whether the collect is physically feasible. How much throughput the network gets.**

**Only the team can settle the rest. What mission value actually means today. Which threshold triggers escalation. What risk is acceptable. When you override the machine.**

**Mission rehearsal is where those two halves meet.**

**Expose: which objective did we actually optimize, and what did we silently defer?**  
**Compare: replay the same inject three ways and look at the outcomes.**  
**Improve: turn the argument into thresholds, handovers, and an audit trail.**

**That is the habit I want you practising in Orbital Detective. Not ‘we got points.’ ‘We can explain the deferral.’**

*[Click.]*

---

## Slide 15 — Protect decision quality under pressure
`AMJED` · 90 seconds · **do not cut**

**This is the slide I want on the table during the exercise.**

**Do not merely fill the schedule. Be ready to defend each allocation as conditions change.**

**Three questions. If you stall, ask them out loud.**

**One. What happens if we wait? Name the consequence and the threshold that would force escalation or retasking.**

**Two. Which collect changes the decision? Buy down the uncertainty that matters. More data is not the same as a better decision.**

**Three. What is hardest to replace? Protect the rare window. Then have a plan for how baseline awareness recovers.**

**Consequence. Information. Scarcity.**

**If your team can answer those three without looking at me, you are ready for the mission brief.**

*[Pause. Let it land. Click.]*

---

## Slide 16 — Agenda (Mission brief)
`AMJED` · 10 seconds

**Mission brief. Two slides, then we stop talking theory.**

*[Click.]*

---

## Slide 17 — The scenario
`AMJED` · 75 seconds

**You are an SDA operator team.**

**You share two spacecraft: LEO and GEO.**

**Targets are passive. No telemetry. No radio ID. You do not get to cheat with a transponder.**

**Everything you learn comes from CCD, optical camera, radar, and laser ranging.**

**If you did not collect it, you do not know it. Guessing will feel like knowledge until the next question scores you zero.**

*[Click.]*

---

## Slide 18 — The mission at a glance
`AMJED` · 75 seconds

**Five sub-missions, in parallel, as objects come into view. You will not finish all of them equally. That is by design.**

**One: constellation analysis, LEO.**  
**Two: debris analysis and triage.**  
**Three: friendly approach, GEO belt.**  
**Four: high-priority intercept. Time-critical. This is the Sensor B problem wearing a different shirt.**  
**Five: orbit determination, LEO.**

**Read all five before you fall in love with the first object that looks pretty on the camera.**

*[Click.]*

---

## Slide 19 — Agenda (Tutorial)
`AMJED` · 10 seconds

**Tutorial. I will go slow here. If you are already in, help the person next to you.**

*[Click.]*

---

## Slide 20 — Accessing Operator
`AMJED` · 2 minutes · **wait for hands**

**Zendir Operator. zendir.io. Log in or sign up.**

**On the dashboard, launch Operator.**

**Every team member can get in. Tablet or desktop. If your laptop is fighting you, use the tablet.**

*[Walk the room. Do not advance until most screens show the dashboard.]*

**If you are stuck on login, raise a hand. Do not debug in silence.**

*[Click.]*

---

## Slide 21 — Connecting
`AMJED` · 2 minutes

**Inside Operator: Connection Settings. Enter the team details we give you.**

**The game name is VMRX.**

**Each team has a colour and a password. We will hand those out. Write them down.**

**Do not share them with other teams. If you wander into someone else’s constellation, you will spend twenty minutes flying the wrong war.**

*[Hand out credentials here if you have not already. Confirm game name out loud twice: “Vee-M-R-X.”]*

*[Click.]*

---

## Slide 22 — Answering questions
`AMJED` · 90 seconds

**You score by answering questions correctly.**

**Read all of the questions before you attempt any of them. I mean that. The high-value ones are not always at the top.**

**Attempt as a team, at any point. You do not wait until the end.**

**No re-attempt. Once it is in, it is in.**

**You are not expected to answer everything. Prioritise what you know. If you are stuck, move. That is the same habit as the scheduler: do not let a flexible puzzle consume the only window you had for the intercept.**

*[Click.]*

---

## Slide 23 — Chat assistant
`AMJED` · 45 seconds

**There is an LLM in the operator. Use it.**

**Ask it about spacecraft state. All team members can use it.**

**If you want a real answer, give it context: the message, the packet, the sensor, the time. ‘What’s going on?’ will get you a shrug in nicer language.**

**It will not fly the spacecraft for you. It will not choose your priority. That is still your job.**

*[Click.]*

---

## Slide 24 — Live demonstration
`BRENTON` lead, `AMJED` support · 10–15 minutes

`AMJED`  
**Brenton is going to drive. Watch the loop: cue, decide, collect, update. Then you will do it with worse information and more people talking.**

`BRENTON` *[adapt to whatever you actually demo]*  
**I’ll show you the two spacecraft, how a sensor is tasked, and what a collect looks like when geometry is good versus when it is not.**  
**Notice how long a slew actually costs you. That cost is why greedy feels fast and still loses the intercept.**

`AMJED` *[after the demo]*  
**Questions on the interface only. Mission questions wait until you are in the exercise.**  
**You have what you need. We are going to start.**

*[Click.]*

---

## Slide 25 — Agenda (MRX)
`AMJED` · 20 seconds

**Mission rehearsal. This is the course.**

**We will be on the floor. If the environment dies, we will freeze time and restart you. Do not invent a workaround that breaks the scenario for everyone else.**

*[Click.]*

---

## Slide 26 — Train. Rehearse. Automate
`BRENTON` or `AMJED` · 45 seconds · **holding slide while teams launch**

**This is the loop you are about to run, just at human speed.**

**Test the maneuver under the conditions you actually have.**  
**Validate the sequence and the fallback.**  
**Practice the handover.**  
**Enhance how the team talks when two missions want the same sensor.**

**Go. Start with the questions. Then fly.**

*[Stop presenting. Circulate.]*

---

## During the MRX (no slides)

Use this as a walkaround script. Do not lecture from the lectern.

- **If a team is camping on constellation analysis:** “What happens to the intercept if you wait one more pass?”  
- **If a team is arguing without tasking:** “Put it in a quadrant. Task now, deadline, reserve, or baseline. Then press something.”  
- **If a team got greedy on a pretty image:** “Which collect changes the decision, and which one just felt good?”  
- **If they ask you the answer:** “I can confirm the interface. I will not confirm the object.”  
- **If they are crushed on time:** “Protect scarcity. Let baseline awareness recover later.”

Call a five-minute warning. Then a one-minute freeze for answers already in flight.

---

## Slide 27 — Boyce quote (closer, if you have time)
`BRENTON` · 40 seconds

**UNSW Canberra used the twin to explore what could have gone wrong in the M2 separation. That is the job: not a perfect run, a wider set of possible runs, before the spacecraft does it for real.**

*[Click only if you still have the room. Otherwise skip to 29.]*

---

## Slide 28 — Ferguson quote
`BRENTON` · 40 seconds

**Will Ferguson’s point, from the cyber side of this community: in a contested domain, the twin plus continuous team exercise is not a nice-to-have.**

**You just did the SDA version of that. The muscle is the same. The injects change.**

*[Click.]*

---

## Slide 29 — References
`AMJED` · 45 seconds

**The numbers I used are on this slide. Little and Frueh. Greve, Hopkinson and Lamont. Siew, Jang, Roberts and Linares. Paul and Lee. Leidos TAP Lab write-up. SSC newsroom on TAP Lab Demo Day.**

**If you want the papers, take a photo. If you want to argue a number, argue it against the paper, not against my memory.**

**Thank you. Brenton and I will stay for questions. If your question is ‘how do we do this on our network,’ start with the three questions from the case study, not with a procurement conversation.**

**Safe travel back to the rest of AMOS.**

---

## If they ask…

**“So we shouldn’t use greedy?”**  
Use it as a baseline. Do not confuse it with a plan. If you cannot name what you deferred, it was not a decision.

**“What’s the right scheduler?”**  
There isn’t one on this slide. Receding horizon and evolutionary methods beat greedy in specific published cases, at extra compute. The operator problem is still value, thresholds, and override.

**“Is 1.1 seconds real?”**  
It is a reported IFT-4 demonstration into UDL, from a first-party case study. Treat it as proof that the chain can be fast, not as a requirement you failed if you take longer in this room.

**“Can we keep the environment?”**  
Don’t promise access you don’t have. Take names. Brenton or you follow up.

**“Is this classified / operationally representative of SSN?”**  
No. Training abstraction. Passive targets, shared LEO and GEO, four sensor types. The scarcity is real. The catalog is not theirs.

---

## Thirty-second version (if the AV dies)

**You cannot observe everything. Greedy takes the best score now and can spend the only window the intercept needed. Priority is a structured argument: consequence, information, scarcity. Orbital Detective gives you two spacecraft, five missions, no identity on the targets. Read all the questions. Don’t share team passwords. Defend the deferral.**

---

## Do not say

- Anything from the old insurance / “pilot’s licence” notes attached to slide 13.  
- “Greedy is always wrong.”  
- “AMOS showed…” as a citation.  
- “Our algorithm beat the SSN.”  
- “1.1 seconds is what ops runs at.”  
- Long partner-logo tours on slide 4.

---

## Pre-flight (the morning of)

- [ ] VMRX is live; one spare game in case a colour-channel dies  
- [ ] Team colours and passwords printed, plus a spare sheet  
- [ ] zendir.io login tested on the house network, not just hotel wifi  
- [ ] Demo account already connected before you take the lectern  
- [ ] Slide 15 printed as a one-pager on each table  
- [ ] Agree with Brenton: who opens, who demos, who closes  
- [ ] Water. This room is four hours.
