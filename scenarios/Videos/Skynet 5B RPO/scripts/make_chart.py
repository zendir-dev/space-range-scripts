"""Render the Scene 3 range-versus-day chart as a PNG sequence and MP4.

Seven days of ellipse shrink cannot be filmed as one continuous sim. This chart
is the multi-day compression for Scene 3 Shot 2.

    python "scenarios/Videos/Skynet 5B RPO/scripts/make_chart.py"

Import `videos/chart_frames/` as an image sequence at 20 fps, or use
`videos/media/range-chart.mp4` when ffmpeg is available.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

SKYNET_DIR = Path(__file__).resolve().parent.parent
VIDEOS_DIR = SKYNET_DIR / "videos"
MEDIA_DIR = VIDEOS_DIR / "media"
FRAMES_DIR = VIDEOS_DIR / "chart_frames"

FPS = 20
WIDTH_PX, HEIGHT_PX = 1920, 1080
DPI = 100

BACKGROUND = "#0B0F1A"
PANEL = "#111827"
GRID = "#1E2638"
TEXT = "#E5E7EB"
MUTED = "#6B7280"
RED = "#F87171"
CYAN = "#22D3EE"
WEZ = "#FBBF24"

# Scripted closure milestones (km), illustrative / notional after ~20 km.
MILESTONES = [
    (1.0, 405.0, "Approach"),
    (1.7, 150.0, "Survey stop"),
    (2.8, 60.0, "60 km"),
    (3.8, 20.0, "Ellipse 20 km"),
    (4.3, 10.0, "Ellipse 10 km"),
    (5.3, 5.0, "Ellipse 5 km"),
    (6.5, 3.6, "1.8 × 3.6 km"),
    (6.9, 1.4, "Inside 1 mile"),
    (7.1, 1.4, "Hold"),
]

HOLD_IN_S = 1.5
SWEEP_S = 10.0
HOLD_OUT_S = 2.5


def interpolate_range(day: float) -> float:
    points = [(d, r) for d, r, _ in MILESTONES]
    if day <= points[0][0]:
        return points[0][1]
    if day >= points[-1][0]:
        return points[-1][1]
    for (d0, r0), (d1, r1) in zip(points, points[1:]):
        if d0 <= day <= d1:
            if d1 == d0:
                return r1
            t = (day - d0) / (d1 - d0)
            # Log interpolation keeps early large ranges readable.
            return 10 ** (math_log10(r0) + t * (math_log10(r1) - math_log10(r0)))
    return points[-1][1]


def math_log10(value: float) -> float:
    import math

    return math.log10(max(value, 0.1))


def draw_frame(day: float, path: Path) -> None:
    fig = plt.figure(figsize=(WIDTH_PX / DPI, HEIGHT_PX / DPI), dpi=DPI, facecolor=BACKGROUND)
    ax = fig.add_axes([0.08, 0.12, 0.84, 0.78])
    ax.set_facecolor(PANEL)
    ax.set_xlim(0.8, 7.4)
    ax.set_ylim(0.5, 500.0)
    ax.set_yscale("log")
    ax.set_xlabel("Day", color=TEXT, fontsize=16)
    ax.set_ylabel("Range to SKYNET 5B (km)", color=TEXT, fontsize=16)
    ax.tick_params(colors=TEXT, labelsize=12)
    for spine in ax.spines.values():
        spine.set_color(GRID)
    ax.grid(True, which="both", color=GRID, alpha=0.8)

    days = [p[0] for p in MILESTONES]
    ranges = [p[1] for p in MILESTONES]
    revealed_days = [d for d in days if d <= day + 1e-9]
    revealed_ranges = [r for d, r in zip(days, ranges) if d <= day + 1e-9]

    # Future path, dimmed.
    ax.plot(days, ranges, color=MUTED, linewidth=2.0, linestyle="--", alpha=0.35)
    if len(revealed_days) >= 2:
        ax.plot(revealed_days, revealed_ranges, color=RED, linewidth=3.0)
    elif revealed_days:
        ax.scatter(revealed_days, revealed_ranges, color=RED, s=40, zorder=3)

    ax.axhline(1.6, color=WEZ, linestyle=":", linewidth=1.5, alpha=0.9)
    ax.text(7.15, 1.85, "1 MILE", color=WEZ, fontsize=11, ha="right")

    current_range = interpolate_range(day)
    ax.axvline(day, color=CYAN, linewidth=1.5, alpha=0.9)
    ax.scatter([day], [current_range], color=CYAN, s=60, zorder=4)

    label = next((text for d, _, text in MILESTONES if abs(d - day) < 0.05), "")
    title = "RED-1 RANGE TO SKYNET 5B"
    ax.set_title(title, color=TEXT, fontsize=22, pad=14, loc="left")
    ax.text(
        0.98,
        0.95,
        f"DAY {day:.1f}  ·  {current_range:.1f} km",
        transform=ax.transAxes,
        ha="right",
        va="top",
        color=CYAN,
        fontsize=16,
        fontweight="bold",
    )
    if label:
        ax.text(
            0.98,
            0.88,
            label.upper(),
            transform=ax.transAxes,
            ha="right",
            va="top",
            color=TEXT,
            fontsize=13,
        )
    ax.text(
        0.01,
        -0.10,
        "Illustrative exercise timing · close approach notional",
        transform=ax.transAxes,
        ha="left",
        va="top",
        color=MUTED,
        fontsize=11,
    )

    fig.savefig(path, facecolor=BACKGROUND)
    plt.close(fig)


def render_frames() -> list[Path]:
    if FRAMES_DIR.exists():
        shutil.rmtree(FRAMES_DIR)
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)

    total_s = HOLD_IN_S + SWEEP_S + HOLD_OUT_S
    total_frames = int(round(total_s * FPS))
    day_start = MILESTONES[0][0]
    day_end = MILESTONES[-1][0]
    paths: list[Path] = []

    for index in range(total_frames):
        t = index / FPS
        if t <= HOLD_IN_S:
            day = day_start
        elif t >= HOLD_IN_S + SWEEP_S:
            day = day_end
        else:
            u = (t - HOLD_IN_S) / SWEEP_S
            day = day_start + u * (day_end - day_start)
        path = FRAMES_DIR / f"frame_{index:04d}.png"
        draw_frame(day, path)
        paths.append(path)
    return paths


def encode_mp4(frame_count: int) -> None:
    ffmpeg = shutil.which("ffmpeg")
    out = MEDIA_DIR / "range-chart.mp4"
    if not ffmpeg:
        print("ffmpeg not found; PNG sequence is in videos/chart_frames/")
        return
    cmd = [
        ffmpeg,
        "-y",
        "-framerate",
        str(FPS),
        "-i",
        str(FRAMES_DIR / "frame_%04d.png"),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "18",
        str(out),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    print(f"Wrote {out} ({frame_count / FPS:.1f}s, {frame_count} frames)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    paths = render_frames()
    print(f"Wrote {len(paths)} frames to {FRAMES_DIR}")
    encode_mp4(len(paths))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
