"""Offline smoke checks for Scene 4 (inspector) and Scene 5 (jammer).

Validates that generated scenario JSON contains the Operator payloads and
team frequencies needed for the live takes. Does not launch Studio.

    python "scenarios/Videos/Skynet 5B RPO/scripts/smoke_check.py"
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

SKYNET_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = SKYNET_DIR / "config"

BLUE_FREQUENCY_MHZ = 8000.0


def load(name: str) -> dict:
    path = CONFIG_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}; run generate_scenarios.py first")
    return json.loads(path.read_text(encoding="utf-8"))


def component_names(asset: dict) -> set[str]:
    return {entry["name"] for entry in asset["components"]}


def component_classes(asset: dict) -> set[str]:
    return {entry["class"] for entry in asset["components"]}


def find_asset(scenario: dict, asset_id: str) -> dict:
    return next(entry for entry in scenario["assets"]["space"] if entry["id"] == asset_id)


def check_section_4(scenario: dict) -> list[str]:
    errors: list[str] = []
    try:
        inspector = find_asset(scenario, "SC_BLUE_INSPECTOR")
    except StopIteration:
        return ["section_4 missing SC_BLUE_INSPECTOR"]

    names = component_names(inspector)
    if "OTC-INS Optical Tracking Camera" not in names:
        errors.append("inspector missing OTC-INS Optical Tracking Camera")
    if "LRP-INS Laser Ranging Payload" not in names:
        errors.append("inspector missing LRP-INS Laser Ranging Payload")

    blue = scenario["assets"]["collections"][0]["space_assets"]
    if "SC_BLUE_INSPECTOR" not in blue:
        errors.append("Blue collection does not include inspector")
    if "SC_SKYNET_5B" not in blue:
        errors.append("Blue collection does not include SKYNET 5B")
    if scenario["simulation"]["speed"] > 10.0:
        errors.append("section_4 speed exceeds action cap")
    return errors


def check_section_5(scenario: dict) -> list[str]:
    errors: list[str] = []
    try:
        red = find_asset(scenario, "SC_RED_1")
    except StopIteration:
        return ["section_5 missing SC_RED_1"]

    classes = component_classes(red)
    names = component_names(red)
    if "Jammer" not in classes:
        errors.append("RED-1 missing Jammer component")
    if "XJ-R1 X-Band Jammer" not in names:
        errors.append("RED-1 missing XJ-R1 X-Band Jammer name")

    blue_team = next(team for team in scenario["teams"] if team["name"] == "Blue")
    red_team = next((team for team in scenario["teams"] if team["name"] == "Red"), None)
    if blue_team["frequency"] != BLUE_FREQUENCY_MHZ:
        errors.append(
            f"Blue frequency is {blue_team['frequency']}, expected {BLUE_FREQUENCY_MHZ}"
        )
    if red_team is None:
        errors.append("section_5 missing Red team (needed to command jammer)")
    else:
        if "SC_RED_1" not in scenario["assets"]["collections"][1]["space_assets"]:
            errors.append("Red collection does not include RED-1")

    jam_events = [
        event
        for event in scenario["events"]
        if event.get("Target") == "Guidance"
        and "Jammer" in event.get("Name", "")
    ]
    if not jam_events:
        errors.append("section_5 missing jammer pointing Guidance event")
    if "notional" not in scenario["metadata"]["brief"].lower():
        errors.append("section_5 brief must state jamming is notional")
    if scenario["simulation"]["speed"] > 10.0:
        errors.append("section_5 speed exceeds action cap")
    return errors


def main() -> int:
    errors: list[str] = []
    section_4 = load("section_4.json")
    section_5 = load("section_5.json")
    errors.extend(check_section_4(section_4))
    errors.extend(check_section_5(section_5))

    if errors:
        print("Smoke check FAILED:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("Smoke check PASSED for Scene 4 (inspector) and Scene 5 (jammer).")
    print("Live Operator steps are in notes/smoke_check.md — run those in Studio.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
