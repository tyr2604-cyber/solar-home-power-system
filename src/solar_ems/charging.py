"""Schedule-aware charge planner.

The grid is only available in windows that are published in advance.
The planner picks the charging strategy from the length of the next window:

* long window (>= ``fast_threshold_h``): BALANCED - moderate current that
  spreads the charge over the window, cells stay cool, target up to 100 %.
* short window: FAST - maximum current, fans and liquid cooling at full
  power, and stop at 80 % SoC, because the last 20 % of a Li-ion charge is
  slow and produces the most heat.
"""
from __future__ import annotations

from dataclasses import dataclass

from .models import BatteryConfig, ChargeMode, CoolingLevel


@dataclass
class ChargePlan:
    mode: ChargeMode
    current_a: float
    soc_target: float
    cooling: CoolingLevel
    reason: str


def plan_charge(battery: BatteryConfig, soc: float, window_hours: float | None,
                battery_temp_c: float = 25.0, fast_threshold_h: float = 2.5,
                full_target: float = 1.0, window_length_h: float | None = None) -> ChargePlan:
    """``window_hours`` = grid time left; ``window_length_h`` = full length of the
    current window from the schedule (decides the strategy, defaults to time left)."""
    if window_hours is None:
        window_hours = 24.0  # no outage announced: behave like a normal UPS
    if window_length_h is None:
        window_length_h = window_hours

    if battery_temp_c >= 45.0:
        return ChargePlan(ChargeMode.IDLE, 0.0, soc, CoolingLevel.MAX,
                          "battery too hot - charging paused, cooling at max")
    if battery_temp_c <= 0.0:
        return ChargePlan(ChargeMode.IDLE, 0.0, soc, CoolingLevel.OFF,
                          "battery below 0 C - Li-ion must not be charged")

    fast = window_length_h < fast_threshold_h
    target = battery.fast_charge_soc_cap if fast else full_target
    if soc >= target:
        return ChargePlan(ChargeMode.IDLE, 0.0, target, CoolingLevel.PASSIVE,
                          "target state of charge reached")

    missing_ah = (target - soc) * battery.capacity_ah
    # CV phase above ~80 % takes longer - plan with 15 % margin
    needed_a = missing_ah / max(window_hours * 0.85, 0.1)

    if fast:
        current = battery.max_charge_a
        cooling = CoolingLevel.MAX
        reason = f"short grid window ({window_length_h:.1f} h): fast charge to {target:.0%}"
    else:
        current = min(max(needed_a, 10.0), battery.balanced_charge_a)
        cooling = CoolingLevel.FANS if current > 0.6 * battery.balanced_charge_a else CoolingLevel.PASSIVE
        reason = f"long grid window ({window_length_h:.1f} h): {current:.0f} A spread over the window"

    # thermal derating between 35 and 45 C
    if battery_temp_c > 35.0:
        factor = max(0.2, 1 - (battery_temp_c - 35.0) / 10.0)
        current *= factor
        cooling = CoolingLevel.MAX
        reason += f", derated to {factor:.0%} at {battery_temp_c:.0f} C"

    mode = ChargeMode.FAST if fast else ChargeMode.BALANCED
    return ChargePlan(mode, round(current, 1), target, cooling, reason)
