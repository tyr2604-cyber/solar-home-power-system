"""Command line interface.

    python -m solar_ems status --soc 0.65 --load 180
    python -m solar_ems plan --soc 0.4 --window 2
    python -m solar_ems simulate --days 7 --pattern "0-4,8-10,16-20" --csv week.csv
    python -m solar_ems autonomy
"""
from __future__ import annotations

import argparse
import sys

from .charging import plan_charge
from .estimator import format_runtime, runtime_hours
from .models import BatteryConfig
from .schedule import OutageSchedule
from .simulator import autonomy_days, simulate


def _pattern(text: str) -> list[tuple[float, float]]:
    out = []
    for part in text.split(","):
        a, b = part.split("-")
        out.append((float(a), float(b)))
    return out


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="solar_ems", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("status", help="runtime forecast for a state of charge and load")
    s.add_argument("--soc", type=float, required=True)
    s.add_argument("--load", type=float, required=True, help="W")
    s.add_argument("--pv", type=float, default=0.0, help="W")

    pl = sub.add_parser("plan", help="charge plan for the next grid window")
    pl.add_argument("--soc", type=float, required=True)
    pl.add_argument("--window", type=float, required=True, help="hours of grid")
    pl.add_argument("--temp", type=float, default=25.0)

    sm = sub.add_parser("simulate", help="simulate days with an outage schedule")
    sm.add_argument("--days", type=int, default=7)
    sm.add_argument("--pattern", default="0-4,8-10,16-20", help="daily grid-ON windows")
    sm.add_argument("--pv-peak", type=float, default=1800.0)
    sm.add_argument("--csv")

    sub.add_parser("autonomy", help="days on battery alone at essential load")

    a = p.parse_args(argv)
    bat = BatteryConfig()

    if a.cmd == "status":
        rt = runtime_hours(bat, a.soc, a.load - a.pv)
        print(f"Battery {a.soc:.0%} of {bat.energy_wh / 1000:.1f} kWh, net load {a.load - a.pv:.0f} W")
        print(f"Runtime: {format_runtime(rt)}")
    elif a.cmd == "plan":
        cp = plan_charge(bat, a.soc, a.window, a.temp)
        print(f"{cp.mode.value.upper()}: {cp.current_a} A -> {cp.soc_target:.0%}, cooling {cp.cooling.name}")
        print(cp.reason)
    elif a.cmd == "simulate":
        sched = OutageSchedule.repeating(_pattern(a.pattern), a.days)
        r = simulate(sched, a.days * 24, pv_peak_w=a.pv_peak)
        print(f"Simulated {a.days} days, {r.hours_on_battery:.0f} h on battery")
        print(f"Minimum SoC: {r.min_soc:.0%}   unserved energy: {r.unserved_wh:.0f} Wh")
        if a.csv:
            r.to_csv(a.csv)
            print(f"Wrote {a.csv}")
    elif a.cmd == "autonomy":
        print(f"No grid, no sun, essential loads: {autonomy_days():.1f} days")
        print(f"No grid, with 1.8 kWp solar:      {autonomy_days(pv_peak_w=1800):.1f}+ days (capped at 14)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
