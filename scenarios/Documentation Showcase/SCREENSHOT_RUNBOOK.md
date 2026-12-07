# Screenshot runbook

This runbook creates the UI state needed by `docs/PHASE1_OPERATOR_SCREENSHOTS.md` (or the draft checklist under the Operator docs).

## 1. Host the scenario

1. Open Studio.
2. Load `documentation_showcase.json`.
3. Open Space Range settings.
4. Set a unique game name, such as `DOCS SHOWCASE`.
5. Set a throwaway six-character admin password.
6. Publish `documentation_showcase_brief.md` as the scenario brief.
7. Connect the Space Range client.
8. Leave the simulation paused at T+0.

Check the Studio log before continuing. Confirm there are no failed component, bus-connection, question, or event parses.

## 2. Join-flow screenshots

Open `https://operator.zendir.io/operator/`.

Capture:

1. Welcome
2. Exercise name
3. Confirm session card
4. Team roster (Blue + Green)
5. Team Blue access-code entry
6. Post-join overview / leaderboard

Team Blue:

```text
Team ID: 111111
Password: BLUE01
```

## 3. Static in-session screenshots (simulation paused)

Use Team Blue unless noted.

- Brief
- Tasks / Your tasks
- Tasks / Leaderboard (submit one correct answer on each team first if scores are empty)
- Mission Assistant / Chat
- Telemetry controls
- Commands / Guidance with Nadir, Location, and Relative fields expanded
- Commands / Power Bus Configuration
- Commands / Fuel Bus Configuration
- Commands / Jammer, Thruster, Rendezvous, Docking
- Camera / Camera Capture (switch between Wide Field Camera and Science CCD)
- Repair (Component Reset + Telemetry Controls + Packet Schemas)
- Limits / New limit form

## 4. Populate telemetry and analytics

1. Start the simulation at 1×.
2. From Team Blue, request a configuration report if the controls have not populated.
3. Request **Downlink Data**.
4. Wait for several pings.
5. Add a battery lower limit in Limits.
6. Plot Battery / charge telemetry.
7. Set Guidance to **Location** at `-33.86, 151.21`.
8. Capture an image named `Sydney Documentation Target`.
9. Downlink again.

Now capture:

- Top bar with clock, link, battery, storage, ground, packets, images, failed
- Uplink + Downlink budgets
- Messages packet list + Packet Detail
- Plots with a populated line series + Statistics
- Map with ground track and current position
- Camera gallery with the downlinked image
- Logs
- Timeline

## 5. Schedule screenshot

Schedule at least two commands several minutes ahead:

- A Nadir guidance command
- A camera capture

Open Schedule and capture the **Upcoming** list. After one executes, capture Upcoming/Past if useful.

## 6. Intercept screenshot

1. Keep Team Blue open.
2. Join Team Green in a second browser/profile.
3. From Team Green, send several commands (Guidance, Downlink, or Jammer).
4. Downlink on Team Blue.
5. Open **Intercept** on Team Blue and select an intercepted record.

## 7. Fault and Repair screenshots

Let the scenario reach T+600 (or temporarily increase simulation speed in admin).

At T+600:

1. Open Timeline — `Reaction Wheel Stuck` should be visible.
2. Check Logs and telemetry.
3. Open Repair.
4. Select **Reaction Wheels** in Component Reset.
5. Capture the confirmation state, then reset it.
6. Wait ~20 simulation seconds for recovery.

Continue to T+750 if a `NO LOCATION DATA` / GPS-fault troubleshooting screenshot is desired.

## 8. End-of-exercise screenshots

Submit a mix of:

- Correct answer
- Incorrect answer
- Partial checkbox answer

Use admin controls to stop/end the exercise, then capture:

- Tasks / Debrief
- Exercise complete overlay
- Final leaderboard

## Suggested clean-run approach

Use separate scenario runs:

1. **Clean static run** — join, brief, controls, configuration panels
2. **Telemetry run** — messages, plots, map, camera, logs
3. **Fault run** — timeline, repair, failed states
4. **Completion run** — tasks, leaderboard, debrief

This avoids old fault state or packet history making unrelated screenshots confusing.
