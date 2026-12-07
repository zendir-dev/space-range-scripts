# Operator Documentation Showcase

This scenario exists to finish the Phase 1 Space Range Operator documentation. It is deliberately capability-heavy rather than mission-realistic.

## Files

- `documentation_showcase.json` — load this scenario in Studio
- `documentation_showcase_brief.md` — participant brief to publish with the scenario
- `SCREENSHOT_RUNBOOK.md` — deterministic workflow for populating every Operator page needed by the documentation

## Credentials

| Role | Team ID | Password | RF key | Frequency |
| --- | ---: | --- | ---: | ---: |
| Team Blue (canonical screenshots) | `111111` | `BLUE01` | `42` | `612 MHz` |
| Team Green (traffic / leaderboard) | `222222` | `GREEN2` | `87` | `745 MHz` |

Use a unique game name when hosting, for example:

```text
DOCS SHOWCASE
```

The admin password is configured in Studio's Space Range settings, not in scenario JSON. Use a throwaway six-character value for the screenshot session.

## Capability coverage

Each team receives a **Pathfinder** spacecraft with:

- Guidance computer and reaction wheels
- Receiver, transmitter, storage, and three-second pings
- Wide Field Camera and Charge Coupled Device (CCD)
- GPS, magnetometer, gyroscope, EM sensor, radar, and laser range finder
- Power bus: switch, fuse, diode, limiter, regulator, sink, monitored telemetry
- Fuel bus: two tanks, three valves, powered pump, and three cold-gas thrusters
- Jammer and uplink intercept
- RPO software and docking adapter
- A neutral **Atlas Docking Target** with a compatible adapter

The scenario also includes:

- Two teams (for join roster, team switching, leaderboard, and intercept traffic)
- Six ground stations
- A Sydney ground imaging target
- Text, number, select, and checkbox questions
- Spacecraft, GPS, and Cyber timeline events

## Event timeline

| Simulation time | Event | Intended UI |
| ---: | --- | --- |
| T+300 | Guidance noise | Timeline, Logs, Plots, Repair |
| T+450 | Storage corruption | Messages, storage/failed counters |
| T+600 | Reaction wheel stuck | Timeline, fault diagnosis, component reset |
| T+750 | GPS sensor fault | Map / location troubleshooting |
| T+900 | Ping cyber overlay | Messages, Timeline |
| T+1050 | GPS jammer added | Map / GPS telemetry / Timeline |
| T+1200 | GPS jammer removed | Recovery / Timeline |

## Important limitation

Static JSON validation proves the file is syntactically valid and internally consistent, but only Studio can confirm that every plugin component and event model in the installed build instantiates successfully. After the first load, check the Studio log and follow the smoke test in `SCREENSHOT_RUNBOOK.md`.
