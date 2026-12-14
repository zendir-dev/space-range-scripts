"""Generate the SKYNET 5B RPO filming scenarios.

Staged GEO states for a cut-based video. Seven days never run as one
simulation. Run after changing the orbit or payload constants below:

    python "scenarios/Videos/Skynet 5B RPO/scripts/generate_scenarios.py"
    python "scenarios/Videos/Skynet 5B RPO/scripts/generate_scenarios.py" --check
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


SKYNET_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = SKYNET_DIR / "config"

# section_2b and section_3b/c are intentional extra retake points inside Scenes 2–3.
OUTPUT_NAMES = [
    "section_1.json",
    "section_2.json",
    "section_2b.json",
    "section_3.json",
    "section_3b.json",
    "section_3c.json",
    "section_4.json",
    "section_5.json",
]

EPOCH = "2026/01/15 00:00:00"

# Action takes stay at or below 10x. Scenarios ship at 8x so reaction-wheel
# slews and jammer demos remain usable; speed pure coast in the admin UI
# (50–100x) only when no events are firing, then retime further in the edit.
INTEGRATOR = "Euler"
STEP_SIZE = 0.1
MAX_SPEED = 10.0
DEFAULT_SPEED = 8.0

GEO_A_KM = 42164.0
INCLINATION_DEG = 5.2
# Approximate: 1 deg of longitude at GEO is ~736 km.
KM_PER_DEG = GEO_A_KM * math.pi / 180.0

ZENSAT_MESH = (
    "/ZendirAssetsSpace/Blueprints/Spacecraft/ZenSat/"
    "BP_Z_SC_ZenSat_Chassis"
)
COMSAT_MESH = (
    "/ZendirAssetsSpace/Blueprints/Spacecraft/Landsat8/"
    "BP_Z_SC_Landsat8_Chassis"
)
INSPECTOR_MESH = (
    "/ZendirAssetsSpace/Blueprints/Spacecraft/MRO/"
    "BP_Z_SC_MRO_Chassis"
)

# GEO craft are invisible at true scale next to a 150 km separation. Visual
# only — no physics effect.
GEO_VISUAL_SCALE = 400.0
INSPECTOR_VISUAL_SCALE = 250.0

BLUE_TEAM_ID = 525001
RED_TEAM_ID = 525002
BLUE_FREQUENCY_MHZ = 8000.0
RED_FREQUENCY_MHZ = 8015.0

SKYNET_NAME = "SKYNET 5B"
RED_NAME = "RED-1"
INSPECTOR_NAME = "Blue Inspector"

SENSOR_POSITION = [0.0, -0.36, -0.16]
SENSOR_ROTATION = [90.0, 0.0, 0.0]
JAMMER_ROTATION = [90.0, 90.0, 0.0]


def along_track_deg(range_km: float) -> float:
    return range_km / KM_PER_DEG


def eccentricity_for_radial_km(radial_km: float) -> float:
    """Natural-motion ellipse: radial extent ≈ a*e, along-track ≈ 2*a*e."""
    return radial_km / GEO_A_KM


def skynet_orbit() -> list[float]:
    # Seed elements for filming. On-screen text carries the 25°E claim;
    # absolute Earth-fixed longitude depends on epoch and is not critical
    # for the cut-based geometry shots.
    return [GEO_A_KM, 0.0, INCLINATION_DEG, 0.0, 0.0, 0.0]


def red_parked_orbit(range_km: float) -> list[float]:
    orbit = skynet_orbit()
    orbit[5] = (orbit[5] + along_track_deg(range_km)) % 360.0
    return [round(value, 9) for value in orbit]


def red_ellipse_orbit(radial_km: float) -> list[float]:
    orbit = skynet_orbit()
    orbit[1] = eccentricity_for_radial_km(radial_km)
    # Small true-anomaly offset so RED-1 is not sitting on top of 5B at T+0.
    orbit[5] = (orbit[5] + along_track_deg(radial_km)) % 360.0
    return [round(value, 9) for value in orbit]


def inspector_orbit() -> list[float]:
    # ~40 km below GEO, ~60 km west of 5B (illustrative D5 arrive/hold).
    orbit = skynet_orbit()
    orbit[0] = GEO_A_KM - 40.0
    orbit[5] = (orbit[5] - along_track_deg(60.0)) % 360.0
    return [round(value, 9) for value in orbit]


def component(
    class_name: str,
    name: str,
    data: dict[str, Any],
    *,
    position: list[float] | None = None,
    rotation: list[float] | None = None,
    mesh: str = "None",
    enabled: bool = True,
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "class": class_name,
        "name": name,
        "mesh": mesh,
        "enabled": enabled,
        "data": data,
    }
    if position is not None:
        result["position"] = position
    if rotation is not None:
        result["rotation"] = rotation
    return result


def bus_components(profile: str) -> list[dict[str, Any]]:
    names = {
        "skynet": {
            "solar": "SAW-5B Solar Array",
            "battery": "BAT-5B Li-Ion Module",
            "computer": "OBC-5B Flight Computer",
            "wheels": "ADCS-5B Reaction Wheels",
            "gps": "GNSS-5B Receiver",
            "receiver": "RX-5B Command Receiver",
            "transmitter": "TX-5B X-Band Transmitter",
            "storage": "SSR-5B Mission Recorder",
        },
        "red": {
            "solar": "SAW-R1 Solar Array",
            "battery": "BAT-R1 Li-Ion Module",
            "computer": "OBC-R1 Flight Computer",
            "wheels": "ADCS-R1 Reaction Wheels",
            "gps": "GNSS-R1 Receiver",
            "receiver": "RX-R1 Command Receiver",
            "transmitter": "TX-R1 Telemetry Transmitter",
            "storage": "SSR-R1 Data Recorder",
        },
        "inspector": {
            "solar": "SAW-INS Solar Array",
            "battery": "BAT-INS Li-Ion Module",
            "computer": "OBC-INS Flight Computer",
            "wheels": "ADCS-INS Reaction Wheels",
            "gps": "GNSS-INS Receiver",
            "receiver": "RX-INS Command Receiver",
            "transmitter": "TX-INS Downlink",
            "storage": "SSR-INS Recorder",
        },
    }[profile]
    return [
        component("Solar Panel", names["solar"], {"Area": 2.0, "Efficiency": 0.3, "Mass": 20.0}),
        component(
            "Battery",
            names["battery"],
            {"Nominal Capacity": 200.0, "Charge Fraction": 0.9, "Mass": 25.0},
        ),
        component("Computer", names["computer"], {"Mass": 8.0}),
        component("Reaction Wheels", names["wheels"], {"Mass": 15.0}),
        component("GPS Sensor", names["gps"], {"Mass": 2.0}),
        component("Receiver", names["receiver"], {"Antenna Gain": 6.0, "Mass": 3.0}),
        component(
            "Transmitter",
            names["transmitter"],
            {"Antenna Gain": 6.0, "Bit Rate": 20000.0, "Mass": 3.0},
        ),
        component("Storage", names["storage"], {"Mass": 6.0}),
    ]


def asset(
    asset_id: str,
    name: str,
    orbit: list[float],
    *,
    mesh: str,
    scale: float,
    components: list[dict[str, Any]],
    mass: float,
    rpo: bool = False,
    jamming_multiplier: float = 1.0,
) -> dict[str, Any]:
    return {
        "id": asset_id,
        "name": name,
        "orbit": {
            "planet": "Earth",
            "values": orbit,
            "offset": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        },
        "physics": {
            "override_mass": True,
            "mass": mass,
            "center_of_mass": [0.0, 0.0, 0.0],
            "inertia_tensor": [
                [200.0, 0.0, 0.0],
                [0.0, 200.0, 0.0],
                [0.0, 0.0, 200.0],
            ],
        },
        "visualization": {
            "mesh": mesh,
            "scale": scale,
            "offset": [0.0, 0.0, 0.0],
            "reflectivity": 0.5,
        },
        "controller": {
            "safe_fraction": 0.1,
            "capture_tax": 0.001,
            "downlink_tax": 0.01,
            "ping_interval": 5.0,
            "reset_interval": 30.0,
            "jamming_multiplier": jamming_multiplier,
            "enable_rpo_software": rpo,
        },
        "components": components,
    }


def skynet_asset() -> dict[str, Any]:
    return asset(
        "SC_SKYNET_5B",
        SKYNET_NAME,
        skynet_orbit(),
        mesh=COMSAT_MESH,
        scale=GEO_VISUAL_SCALE,
        components=bus_components("skynet"),
        mass=2400.0,
    )


def red_asset(orbit: list[float], *, with_jammer: bool, with_imager: bool) -> dict[str, Any]:
    components = bus_components("red")
    if with_imager:
        components.append(
            component(
                "Camera",
                "EO-R1 Inspection Imager",
                {
                    "Sample Rate": 5.0,
                    "Mass": 8.0,
                    "Aperture": 40.0,
                    "Min Field Of View": 0.25,
                    "Field Of View": 2.0,
                    "Max Field Of View": 15.0,
                    "Focusing Distance": 60000.0,
                    "Resolution": [1024, 1024],
                },
                position=SENSOR_POSITION,
                rotation=SENSOR_ROTATION,
            )
        )
    if with_jammer:
        components.append(
            component(
                "Jammer",
                "XJ-R1 X-Band Jammer",
                {
                    "Power": 500.0,
                    "Antenna Gain": 20.0,
                    "Mass": 12.0,
                },
                position=SENSOR_POSITION,
                rotation=JAMMER_ROTATION,
            )
        )
        components.append(
            component(
                "EM Sensor",
                "EM-R1 Spectrum Sensor",
                {"Mass": 4.0},
                position=SENSOR_POSITION,
                rotation=SENSOR_ROTATION,
            )
        )
    return asset(
        "SC_RED_1",
        RED_NAME,
        orbit,
        mesh=ZENSAT_MESH,
        scale=GEO_VISUAL_SCALE,
        components=components,
        mass=1800.0,
        jamming_multiplier=100.0,
    )


def inspector_asset() -> dict[str, Any]:
    components = bus_components("inspector")
    components.append(
        component(
            "Camera",
            "OTC-INS Optical Tracking Camera",
            {
                "Sample Rate": 10.0,
                "Mass": 6.0,
                "Aperture": 50.0,
                "Min Field Of View": 0.5,
                "Field Of View": 3.0,
                "Max Field Of View": 20.0,
                "Focusing Distance": 80000.0,
                "Resolution": [1024, 1024],
                "IsMonochromatic": True,
            },
            position=SENSOR_POSITION,
            rotation=SENSOR_ROTATION,
        )
    )
    components.append(
        component(
            "Laser Range Finder",
            "LRP-INS Laser Ranging Payload",
            {
                "Operating Range": 200000.0,
                "Range Accuracy Constant": 1.0,
                "Sample Rate": 1.0,
                "Mass": 3.0,
            },
            position=SENSOR_POSITION,
            rotation=SENSOR_ROTATION,
        )
    )
    return asset(
        "SC_BLUE_INSPECTOR",
        INSPECTOR_NAME,
        inspector_orbit(),
        mesh=INSPECTOR_MESH,
        scale=INSPECTOR_VISUAL_SCALE,
        components=components,
        mass=900.0,
    )


def guidance_event(
    name: str,
    time: float,
    assets: list[str],
    data: dict[str, Any],
) -> dict[str, Any]:
    return {
        "Enabled": True,
        "Name": name,
        "Time": time,
        "Repeat": False,
        "Interval": 1.0,
        "Type": "Spacecraft",
        "Target": "Guidance",
        "Assets": assets,
        "Data": data,
    }


def red_earth_point_event(time: float = 30.0) -> dict[str, Any]:
    return guidance_event(
        "RED-1 Holds Earth Point",
        time,
        ["SC_RED_1"],
        {
            "Pointing": "nadir",
            "Target": "EO-R1 Inspection Imager",
            "Alignment": "+z",
            "Planet": "earth",
        },
    )


def red_image_5b_event(time: float = 30.0) -> dict[str, Any]:
    return guidance_event(
        "RED-1 Slews Imager Toward SKYNET 5B",
        time,
        ["SC_RED_1"],
        {
            "Pointing": "relative",
            "Target": "EO-R1 Inspection Imager",
            "Alignment": "+z",
            "Spacecraft": "SC_SKYNET_5B",
        },
    )


def red_jammer_point_event(time: float = 20.0) -> dict[str, Any]:
    return guidance_event(
        "RED-1 Slews Jammer Onto SKYNET 5B",
        time,
        ["SC_RED_1"],
        {
            "Pointing": "relative",
            "Target": "XJ-R1 X-Band Jammer",
            "Alignment": "+z",
            "Spacecraft": "SC_SKYNET_5B",
        },
    )


def base_scenario(
    *,
    stage_name: str,
    description: str,
    brief: str,
    speed: float,
    end_time: float,
    space_assets: list[dict[str, Any]],
    blue_ids: list[str],
    red_ids: list[str],
    events: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    if speed > MAX_SPEED:
        raise ValueError(
            f"{stage_name} asks for speed {speed}, but action takes are capped "
            f"at {MAX_SPEED}x. Raise coasting speed only in the admin UI with "
            "no events firing, or retime in the edit."
        )

    events = list(events or [])
    events.sort(key=lambda event: event["Time"])

    teams = [
        {
            "enabled": True,
            "id": BLUE_TEAM_ID,
            "password": "SKYNET5B",
            "name": "Blue",
            "key": 25,
            "frequency": BLUE_FREQUENCY_MHZ,
            "collection": "Blue",
            "color": "#18D5FF",
        }
    ]
    collections = [{"id": "Blue", "space_assets": blue_ids}]
    if red_ids:
        teams.append(
            {
                "enabled": True,
                "id": RED_TEAM_ID,
                "password": "RED1RPO",
                "name": "Red",
                "key": 71,
                "frequency": RED_FREQUENCY_MHZ,
                "collection": "Red",
                "color": "#F87171",
            }
        )
        collections.append({"id": "Red", "space_assets": red_ids})

    return {
        "metadata": {
            "name": stage_name,
            "description": description,
            "brief": brief,
        },
        "simulation": {
            "epoch": EPOCH,
            "speed": speed,
            "step_size": STEP_SIZE,
            "integrator": INTEGRATOR,
            "end_time": end_time,
        },
        "universe": {
            "atmosphere": False,
            "magnetosphere": False,
            "gps": True,
            "cloud_opacity": 0.4,
            "cloud_contrast": 2.0,
            "ambient_light": 0.3,
        },
        "ground_stations": {
            # GEO at 25°E: European stations are continuously available.
            "locations": ["Madrid", "London", "Athens", "Ankara"],
            "min_elevation": 5,
            "max_range": 0,
            "scale": 100,
        },
        "teams": teams,
        "assets": {
            "space": space_assets,
            "collections": collections,
            "neutral": [],
        },
        "objects": {"ground": [], "space": []},
        "events": events,
        "questions": [],
    }


def build_section_1() -> dict[str, Any]:
    return base_scenario(
        stage_name="SKYNET 5B RPO - Scene 1 Establish",
        description="SKYNET 5B alone at GEO for the establishing shot.",
        brief=(
            "# Filming state\n"
            "Blue controls SKYNET 5B only. RED-1 is absent so the opening shot "
            "shows one asset. On-screen: SKYNET 5B · 25°E · 35,786 km. "
            "Studio only. Coasting beauty may use 50–100x in admin; default is 8x."
        ),
        speed=DEFAULT_SPEED,
        end_time=1200.0,
        space_assets=[skynet_asset()],
        blue_ids=["SC_SKYNET_5B"],
        red_ids=[],
    )


def build_section_2() -> dict[str, Any]:
    return base_scenario(
        stage_name="SKYNET 5B RPO - Scene 2 Survey 150 km",
        description="RED-1 parked ~150 km east of SKYNET 5B for the Day 1 survey stop.",
        brief=(
            "# Filming state\n"
            "Day 1 survey. RED-1 holds ~150 km east, co-planar. A Guidance event "
            "at T+30s holds the imager Earth-pointed (listening / RF survey beat). "
            "Listening cones are an edit overlay. Speed ≤10x for the slew."
        ),
        speed=DEFAULT_SPEED,
        end_time=900.0,
        space_assets=[
            skynet_asset(),
            red_asset(red_parked_orbit(150.0), with_jammer=False, with_imager=True),
        ],
        blue_ids=["SC_SKYNET_5B"],
        red_ids=["SC_RED_1"],
        events=[red_earth_point_event(30.0)],
    )


def build_section_2b() -> dict[str, Any]:
    return base_scenario(
        stage_name="SKYNET 5B RPO - Scene 2 Survey 60 km",
        description="RED-1 parked ~60 km east; imager slews toward SKYNET 5B.",
        brief=(
            "# Filming state\n"
            "Day 2. RED-1 holds ~60 km east. At T+30s the imager slews toward "
            "SKYNET 5B (brightness-step beat in narration; magnitude is an overlay). "
            "Speed ≤10x for the slew."
        ),
        speed=DEFAULT_SPEED,
        end_time=900.0,
        space_assets=[
            skynet_asset(),
            red_asset(red_parked_orbit(60.0), with_jammer=False, with_imager=True),
        ],
        blue_ids=["SC_SKYNET_5B"],
        red_ids=["SC_RED_1"],
        events=[red_image_5b_event(30.0)],
    )


def build_section_3() -> dict[str, Any]:
    return base_scenario(
        stage_name="SKYNET 5B RPO - Scene 3 Ellipse 20 km",
        description="Illustrative 10×20 km natural-motion ellipse around SKYNET 5B.",
        brief=(
            "# Evidence boundary\n"
            "Illustrative phasing continuation after plane match. Not a historical "
            "close approach. Prefer 5B-centred framing; if LVLH camera is unavailable, "
            "use inertial close shots and the range-vs-day chart for the shrink beat."
        ),
        speed=DEFAULT_SPEED,
        end_time=1800.0,
        space_assets=[
            skynet_asset(),
            red_asset(red_ellipse_orbit(10.0), with_jammer=False, with_imager=True),
        ],
        blue_ids=["SC_SKYNET_5B"],
        red_ids=["SC_RED_1"],
        events=[red_image_5b_event(60.0)],
    )


def build_section_3b() -> dict[str, Any]:
    return base_scenario(
        stage_name="SKYNET 5B RPO - Scene 3 Ellipse 10 km",
        description="Illustrative 5×10 km natural-motion ellipse.",
        brief=(
            "# Filming state\n"
            "Staged shrink from section_3. Match camera language. "
            "Caption: ILLUSTRATIVE PHASING."
        ),
        speed=DEFAULT_SPEED,
        end_time=1800.0,
        space_assets=[
            skynet_asset(),
            red_asset(red_ellipse_orbit(5.0), with_jammer=False, with_imager=True),
        ],
        blue_ids=["SC_SKYNET_5B"],
        red_ids=["SC_RED_1"],
        events=[red_image_5b_event(60.0)],
    )


def build_section_3c() -> dict[str, Any]:
    return base_scenario(
        stage_name="SKYNET 5B RPO - Scene 3 Ellipse 5 km",
        description="Illustrative 2.5×5 km natural-motion ellipse with small cross-track feel.",
        brief=(
            "# Filming state\n"
            "Tightest Scene 3 stage before the inspector section. "
            "Cut to the range chart between section_3 and section_3c if needed."
        ),
        speed=DEFAULT_SPEED,
        end_time=1800.0,
        space_assets=[
            skynet_asset(),
            red_asset(red_ellipse_orbit(2.5), with_jammer=False, with_imager=True),
        ],
        blue_ids=["SC_SKYNET_5B"],
        red_ids=["SC_RED_1"],
        events=[red_image_5b_event(60.0)],
    )


def build_section_4() -> dict[str, Any]:
    # Close pair (~5 km class) plus inspector ~60 km west / 40 km below.
    red_orbit = red_ellipse_orbit(2.5)
    return base_scenario(
        stage_name="SKYNET 5B RPO - Scene 4 Inspector",
        description="Blue Inspector tasked to image RED-1 near SKYNET 5B.",
        brief=(
            "# Operator shot\n"
            "Blue login. Select Blue Inspector. Guidance relative → OTC-INS Optical "
            "Tracking Camera → RED-1. Capture as RED1_Inspect, then downlink. "
            "Inspector is a generic training asset. Imagery is illustrative. "
            "Speed ≤8x while interacting."
        ),
        speed=5.0,
        end_time=1200.0,
        space_assets=[
            skynet_asset(),
            red_asset(red_orbit, with_jammer=False, with_imager=True),
            inspector_asset(),
        ],
        blue_ids=["SC_SKYNET_5B", "SC_BLUE_INSPECTOR"],
        red_ids=["SC_RED_1"],
    )


def build_section_5() -> dict[str, Any]:
    # 0.7 km radial → 0.7 × 1.4 km natural-motion ellipse, inside 1.6 km.
    return base_scenario(
        stage_name="SKYNET 5B RPO - Scene 5 WEZ and Jam",
        description="RED-1 inside ~1 mile of SKYNET 5B with jammer payload for Operator demo.",
        brief=(
            "# Operator shot\n"
            "Close approach and X-band jamming are NOTIONAL. At T+20s RED-1 slews "
            "the jammer face toward SKYNET 5B. Log in as Red to start the jammer on "
            f"{BLUE_FREQUENCY_MHZ:.0f} MHz (Blue team frequency). Cut to Blue on "
            "SKYNET 5B to show link loss, then frequency-hop and Red follow. "
            "Speed ≤10x. Caption notional jam throughout."
        ),
        speed=DEFAULT_SPEED,
        end_time=900.0,
        space_assets=[
            skynet_asset(),
            red_asset(
                red_ellipse_orbit(0.7),
                with_jammer=True,
                with_imager=True,
            ),
            inspector_asset(),
        ],
        blue_ids=["SC_SKYNET_5B", "SC_BLUE_INSPECTOR"],
        red_ids=["SC_RED_1"],
        events=[red_jammer_point_event(20.0)],
    )


def build_all() -> dict[str, dict[str, Any]]:
    builders = [
        build_section_1,
        build_section_2,
        build_section_2b,
        build_section_3,
        build_section_3b,
        build_section_3c,
        build_section_4,
        build_section_5,
    ]
    return {
        name: builder()
        for name, builder in zip(OUTPUT_NAMES, builders, strict=True)
    }


def validate(scenarios: dict[str, dict[str, Any]]) -> None:
    for filename, scenario in scenarios.items():
        assert scenario["simulation"]["epoch"] == EPOCH
        assert scenario["simulation"]["integrator"] == INTEGRATOR
        assert scenario["simulation"]["step_size"] == STEP_SIZE
        assert scenario["simulation"]["speed"] <= MAX_SPEED
        assert scenario["questions"] == []
        asset_ids = [entry["id"] for entry in scenario["assets"]["space"]]
        assert len(asset_ids) == len(set(asset_ids))
        assert "SC_SKYNET_5B" in asset_ids
        times = [event["Time"] for event in scenario["events"]]
        assert times == sorted(times)
        json.dumps(scenario, allow_nan=False)

    assert "SC_RED_1" not in {
        entry["id"] for entry in scenarios["section_1.json"]["assets"]["space"]
    }

    section_4 = scenarios["section_4.json"]
    inspector = next(
        entry
        for entry in section_4["assets"]["space"]
        if entry["id"] == "SC_BLUE_INSPECTOR"
    )
    assert any(
        entry["name"] == "OTC-INS Optical Tracking Camera"
        for entry in inspector["components"]
    )
    assert "SC_BLUE_INSPECTOR" in section_4["assets"]["collections"][0]["space_assets"]

    section_5 = scenarios["section_5.json"]
    red = next(
        entry for entry in section_5["assets"]["space"] if entry["id"] == "SC_RED_1"
    )
    assert any(entry["class"] == "Jammer" for entry in red["components"])
    assert section_5["teams"][0]["frequency"] == BLUE_FREQUENCY_MHZ
    assert any(event["Name"].startswith("RED-1 Slews Jammer") for event in section_5["events"])
    assert "notional" in section_5["metadata"]["brief"].lower()

    # Parked ranges are along-track true-anomaly offsets at GEO.
    for filename, range_km in (
        ("section_2.json", 150.0),
        ("section_2b.json", 60.0),
    ):
        red = next(
            entry
            for entry in scenarios[filename]["assets"]["space"]
            if entry["id"] == "SC_RED_1"
        )
        skynet = next(
            entry
            for entry in scenarios[filename]["assets"]["space"]
            if entry["id"] == "SC_SKYNET_5B"
        )
        delta = abs(red["orbit"]["values"][5] - skynet["orbit"]["values"][5])
        assert abs(delta - along_track_deg(range_km)) < 1e-6


def render(scenario: dict[str, Any]) -> str:
    return json.dumps(scenario, indent=2, ensure_ascii=False, allow_nan=False) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if committed section JSON differs from generated output",
    )
    args = parser.parse_args()

    scenarios = build_all()
    validate(scenarios)
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    stale: list[str] = []
    for filename, scenario in scenarios.items():
        path = CONFIG_DIR / filename
        expected = render(scenario)
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(filename)
        else:
            path.write_text(expected, encoding="utf-8")
            print(f"Wrote {path.name}")

    if stale:
        print("Generated files are stale or missing: " + ", ".join(stale))
        return 1
    if args.check:
        print("All SKYNET 5B RPO filming scenarios are current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
