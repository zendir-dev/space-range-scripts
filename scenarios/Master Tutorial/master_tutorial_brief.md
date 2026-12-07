# Master Tutorial

**Length:** 15 minutes of wall-clock time (simulation runs at 3×).
**Spacecraft:** Trainer, one per team. Atlas is a shared docking target already nearby.
**Ground mark:** RANGE DRILL, off Sydney.

This pass is practice. Work the six steps below until the two goals on Tasks complete. Everything else on the console is listed so you know where it lives before a scored exercise.

## What to expect

You will join, read the link, point a solar panel at the Sun, take an optical image and a CCD image, and downlink them. The battery starts at 40%, so the charge goal cannot complete until the panels are actually making power. No fault is armed unless your facilitator turns a section on. If an extra goal appears, its name starts with the section, and the matching steps are under "If a section is turned on".

## Learning focuses

### Find the controls

Map, Telemetry, Control, Images, Messages, Repair, and Tasks. The panels stay visible. This pass tells you which one does the job.

### Fly the bus

Point Solar Panel +X at the Sun, confirm the battery climbs, and put the frequency back if a retune fails.

### Get a product off the spacecraft

Capture with Wide Field Camera and with Science CCD, then downlink while a station is in view. Review the picture and the ping.

## How to work

Do these six steps in order. Tasks checks that you did them.

1. **Join and look.** On the Map, find Trainer and the ground mark RANGE DRILL. Open Telemetry and read the battery capacity and your frequency.
2. **Retune, then restore.** Wait until a ground station is in view (Map, or the link budget in Telemetry). Open **Telemetry → Telemetry Controls**, set the frequency to **630 MHz**, and apply. Messages should show a ping on the new frequency. Then set the frequency back to **612 MHz**. If the ping never comes, put the previous frequency back and wait for a better pass. The uplink is refused when nothing is in view.
3. **Charge.** **Control → Guidance.** Target **Solar Panel +X**, mode **Sun**, Apply Guidance. In Telemetry, Solar Panel +X should make more power than Solar Panel -X. Stay on the Sun until the battery passes half.
4. **Two pictures.** **Control → Guidance**, target **Wide Field Camera**, mode **Location**, and aim at the RANGE DRILL mark (about 34°S, 151°E). **Control → Camera**, unit **Wide Field Camera**, Capture Image. Switch the unit to **Science CCD**, set an exposure, and capture again.
5. **Downlink and review.** When a station is in view, **Control → Downlink**. Open **Images** for the frames and **Messages** for the ping. That is transmission review: the picture is not on the ground until the downlink lands.
6. **Stop or go deeper.** If both goals are done, you have used the controls a scored exercise assumes. Stay on the console until the clock ends and click through any panel you have not opened. If your facilitator armed a section, do that section below before you finish.

## Where each control lives

| You need to… | Do this |
| --- | --- |
| Change frequency, key, or bandwidth | Telemetry → Telemetry Controls, during a pass |
| Point at the Sun, nadir, a location, a station, or another craft | Control → Guidance, then Apply Guidance |
| Take an optical image | Camera unit **Wide Field Camera**, then Capture Image |
| Take a CCD image | Camera unit **Science CCD**. Set exposure, then capture |
| Review what you took and what you received | Images, and Messages |
| Send stored data to the ground | Control → Downlink, in view of a station, transmitter powered |
| Open or close a power switch, or reset a fuse | Control → Power |
| Fire a thruster | Fuel: Main Valve open and Feed Pump on. Then Control → Thruster, **Thruster +X**, a few seconds |
| Approach and dock with Atlas | Control → Rendezvous, then Control → Dock |
| Jam | Point the jammer first, then Control → Jammer. It drains the battery |
| Clear a sensor, wheel, or computer fault | Repair → Reset Component, on that component |
| Read a tampered ping | Messages, APID 100. Reset Computer clears a drill overlay marked DRILL |
| Run a command later | Schedule |

## If a section is turned on

Your facilitator arms a section by enabling the events and goals whose names start with that tag. Only do the section you were given. Leave the others.

- **[Link]** The transmitter bit rate drops, then packet corruption starts. Read the link budget. **Repair → Reset** on the Transmitter. A later event can restore the bit rate and clear the corruption if your facilitator armed those too.
- **[Power]** Solar Panel -X degrades, the battery leaks or spikes, or the camera load shorts. Find the bad component in Telemetry and Power, and reset it.
- **[Storage]** Stored data corrupts, or the disk is filled. Downlink what you can, then reset Storage.
- **[Pointing]** Guidance gets noisy. You can still command a mode. Reset the Computer if you cannot hold a point.
- **[Sensors]** GPS, the magnetometer, the EM sensor, or the gyro is faulted. Repair → Reset on that sensor. Compare the GPS fix with the Map.
- **[Wheels]** One reaction wheel sticks, and a later event can free it. While it is stuck, commanding a new pointing mode is slow or fails. Reset Reaction Wheels.
- **[Thrusters]** Thruster +X fires on its own for a short burn, or Thruster -X accepts commands and produces nothing. Watch the fuel and the unexpected acceleration.
- **[Fuel]** The aux valve starts to leak. Close it from the fuel controls.
- **[Docking]** Trainer is commanded to line its docking adapter up with Atlas and start an approach. You can also fly it yourself: Rendezvous, then Dock. Atlas wears the label ATLAS.
- **[GPS]** A spoof region or a jammer comes on, and a later event can clear it. The GPS fix will disagree with the Map. Say so; do not "correct" the orbit to match the spoof.
- **[Cyber]** Pings on APID 100 gain an extra string, `DRILL`. Find it in Messages. Reset Computer to clear the overlay that allows reset.

## For the facilitator

Host the session with a unique game name, `BASICS` plus the event, on the public broker. Two sessions on the same name share a topic. Team **584216**, password **M4TR01**, frequency **612 MHz**.

The six steps and the two goals under `[Core]` are the 15-minute pass. Every other event is fully configured and **disabled**. In Studio, enable a section by turning on the events and objectives whose names start with the same `[Tag]`. Enable a fault and its recovery together only when you want the fault to clear itself. Enable one optional section for a warm-up. Enabling all of them at once stacks faults the crew cannot sort in 15 minutes.

| Next exercise | Arm these tags |
| --- | --- |
| Any first session | `[Core]` only |
| Cyber Defender, or an ethically hacking module with faults | `[Link]` `[Power]` `[Wheels]` `[Sensors]` `[GPS]` `[Cyber]` |
| Orbital Intel | `[Power]` |
| Meridian Sentinel | `[Link]` |
| Lunar Logistics | `[Thrusters]` `[Fuel]` `[Docking]` `[Power]` |
| A docking or thruster demonstration | `[Thrusters]` `[Docking]` |

Goals that are disabled are hidden from the crew. Questions cannot be hidden, so the question list is only the 15-minute pass.
