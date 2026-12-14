# Operator Documentation Showcase

## Mission

Your team operates **Pathfinder**, a capability-rich training spacecraft in low Earth orbit. The exercise is intentionally broad: it gives you a safe place to explore every major panel in the Space Range Operator, capture documentation screenshots, and practise fault recovery.

A neutral spacecraft called **Atlas Docking Target** is flying nearby. A marked vessel near Sydney provides a ground-imaging target.

## What to expect

During the exercise you can:

- Review live uplink and downlink budgets
- Point Pathfinder using inertial, Sun, velocity, nadir, ground, location, and relative modes
- Configure and capture with both the **Wide Field Camera** and **Science CCD**
- Request downlinks and inspect CCSDS Space Packets
- Plot telemetry and configure operating limits
- Operate the power and fuel buses
- Exercise cold-gas thrusters, rendezvous software, and the docking adapter
- Configure the jammer and inspect intercepted uplinks
- Schedule commands and review past execution
- Use Repair to reset a component and download packet schemas

## Learning focuses

1. Build situational awareness before commanding.
2. Confirm the selected asset and radio link.
3. Use the Map and Telemetry panels to decide when to downlink.
4. Use Messages, Plots, Logs, and Timeline together when diagnosing a fault.
5. Reset only the component you have evidence is faulty.

## How to work

- Use **Team Blue** for the canonical documentation screenshots.
- Team Green is available to generate a leaderboard, cross-team activity, jammer traffic, and uplink intercept records.
- Start with the simulation paused at **T+0**. Capture static UI screens first.
- Run the simulation at **1×** while producing telemetry and scheduling commands.
- The first fault occurs at **T+300 seconds**. Later events populate Timeline, Logs, fault telemetry, and Repair workflows.
- Use the questions as sample content; they are designed to exercise text, number, select, and checkbox controls.

## Ground imaging target

The **Documentation Vessel** is near Sydney at:

- Latitude: **-33.86°**
- Longitude: **151.21°**

Use Location pointing, select the Wide Field Camera, capture an image, and downlink it while a ground station is available.

## Safety notes

- This is a documentation and training scenario. There is no real spacecraft or operational network.
- Jamming and cyber events are simulated.
- A component reset takes Pathfinder offline for approximately **20 simulation seconds**.
- If a screenshot requires a clean state, stop and reload the scenario rather than continuing from a faulted run.
