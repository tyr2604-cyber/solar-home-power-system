"""Discharge governor: always keep N days of autonomy for the essential loads.

The battery is split into two virtual parts:

* a **protected reserve** - enough energy to run the critical circuits
  (fridge, router, lights) for ``guaranteed_hours`` (72 h by default)
* the **free energy** above it - available for anything, up to the hardware
  limit (inverter rating, BMS current)

While there is free energy, big consumers (kettle, microwave, tools) get full
power. As the free energy runs out, the allowed output is ramped down smoothly
towards the critical load and non-critical circuits are shed. A load spike can
therefore never eat into the three-day reserve.
"""
from __future__ import annotations

from dataclasses import dataclass

from .estimator import usable_energy_wh
from .models import BatteryConfig, InverterConfig


@dataclass
class GovernorResult:
    limit_w: float
    shed_noncritical: bool
    free_wh: float
    protected_wh: float


class DischargeGovernor:
    def __init__(self, battery: BatteryConfig, inverter: InverterConfig,
                 guaranteed_hours: float = 72.0, critical_load_w: float = 90.0,
                 critical_peak_w: float = 300.0, ramp_wh: float = 500.0) -> None:
        self.battery = battery
        self.inverter = inverter
        self.guaranteed_hours = guaranteed_hours
        self.critical_load_w = critical_load_w      # average draw of essential circuits
        self.critical_peak_w = critical_peak_w      # their peak (fridge compressor start)
        self.ramp_wh = ramp_wh

    @property
    def protected_wh(self) -> float:
        """Battery energy (before inverter losses) reserved for the critical load."""
        return self.critical_load_w * self.guaranteed_hours / self.inverter.efficiency

    def hardware_limit_w(self) -> float:
        bms_limit = self.battery.max_discharge_a * self.battery.voltage_window[0] * self.inverter.efficiency
        return min(self.inverter.rated_power_w, bms_limit)

    def step(self, soc: float, load_w: float, pv_w: float = 0.0) -> GovernorResult:
        free = usable_energy_wh(self.battery, soc) - self.protected_wh
        hw = self.hardware_limit_w() + max(pv_w, 0.0)
        floor = self.critical_peak_w + max(pv_w, 0.0)
        if free >= self.ramp_wh:
            return GovernorResult(hw, False, free, self.protected_wh)
        if free <= 0:
            return GovernorResult(floor, load_w > floor, free, self.protected_wh)
        # smooth ramp between full power and critical-only
        frac = free / self.ramp_wh
        limit = floor + (hw - floor) * frac
        return GovernorResult(limit, load_w > limit, free, self.protected_wh)
