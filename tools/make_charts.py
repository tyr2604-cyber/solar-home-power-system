"""Regenerate the simulation charts used in the docs and the website.

    python tools/make_charts.py
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from solar_ems.schedule import OutageSchedule  # noqa: E402
from solar_ems.simulator import simulate  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "assets", "img")
BG, INK, MUTED, GRID = "#0b1220", "#e6edf7", "#8a97ad", "#1e2a40"
AMBER, BAND = "#f5b82e", "#2a3a58"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "axes.edgecolor": GRID,
                     "text.color": INK, "axes.labelcolor": MUTED, "xtick.color": MUTED,
                     "ytick.color": MUTED})


def style(ax):
    ax.set_facecolor(BG)
    ax.grid(axis="y", color=GRID, lw=1)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def schedule_chart():
    # day 1: long 4 h windows, day 2-3: short 2 h windows (worse schedule)
    from solar_ems.schedule import Window
    w = [Window(0, 4), Window(8, 12), Window(16, 20),
         Window(26, 28), Window(34, 36), Window(42, 44), Window(50, 52), Window(58, 60), Window(66, 68)]
    sched = OutageSchedule(w)
    r = simulate(sched, 72, soc0=0.55, pv_peak_w=0)
    fig, ax = plt.subplots(figsize=(12, 4.6), dpi=150, facecolor=BG)
    style(ax)
    for win in w:
        ax.axvspan(win.start_h, win.end_h, color=BAND, lw=0)
    ax.plot(r.t_h, [s * 100 for s in r.soc], color=AMBER, lw=2.2)
    ax.axhline(80, color=MUTED, lw=1, ls=(0, (4, 4)))
    ax.text(71.5, 81.5, "80 % fast-charge cap", ha="right", color=MUTED, fontsize=11)
    ax.text(2, 5, "grid ON windows (shaded)", color=MUTED, fontsize=11)
    ax.text(12, 103, "4 h windows: balanced charge to 100 %", color=INK, fontsize=11, ha="center")
    ax.text(47, 103, "2 h windows: fast charge + max cooling, stop at 80 %", color=INK, fontsize=11,
            ha="center")
    ax.set_ylim(0, 110); ax.set_xlim(0, 72)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels([f"{v} %" for v in [0, 20, 40, 60, 80, 100]])
    ax.set_xticks(range(0, 73, 12))
    ax.set_xlabel("hours")
    ax.set_ylabel("battery state of charge")
    ax.set_title("Simulated: outage-aware charging over 3 days (no solar)", loc="left", color=INK,
                 fontsize=14, pad=14)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart-schedule.png"), facecolor=BG)


def autonomy_chart():
    r = simulate(None, 24 * 7, essentials_only=True, pv_peak_w=0, stop_at_reserve=True)
    fig, ax = plt.subplots(figsize=(12, 4.6), dpi=150, facecolor=BG)
    style(ax)
    days = [t / 24 for t in r.t_h]
    ax.plot(days, [s * 100 for s in r.soc], color=AMBER, lw=2.2)
    ax.axhline(8, color=MUTED, lw=1, ls=(0, (4, 4)))
    ax.text(0.05, 10, "protected reserve 8 %", color=MUTED, fontsize=11)
    ax.annotate(f"{days[-1]:.1f} days", (days[-1], r.soc[-1] * 100), xytext=(days[-1] - 0.9, 40),
                color=INK, fontsize=14, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=1))
    ax.set_xlim(0, 5.5); ax.set_ylim(0, 105)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels([f"{v} %" for v in [0, 20, 40, 60, 80, 100]])
    ax.set_xlabel("days without grid and without sun")
    ax.set_ylabel("battery state of charge")
    ax.set_title("Simulated: autonomy at essential load (~75 W average)", loc="left", color=INK,
                 fontsize=14, pad=14)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart-autonomy.png"), facecolor=BG)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    schedule_chart()
    autonomy_chart()
    print("charts written to", os.path.abspath(OUT))
