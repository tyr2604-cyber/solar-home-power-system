"""The energy manager: one decision per tick."""
from __future__ import annotations

from .charging import plan_charge
from .discharge import DischargeGovernor
from .estimator import LoadEstimator, runtime_hours
from .models import BatteryConfig, ChargeMode, CoolingLevel, Decision, GridState, InverterConfig, SystemState


class EnergyManager:
    def __init__(self, battery: BatteryConfig | None = None,
                 inverter: InverterConfig | None = None,
                 guaranteed_hours: float = 72.0) -> None:
        self.battery = battery or BatteryConfig()
        self.inverter = inverter or InverterConfig()
        self.load = LoadEstimator()
        self.governor = DischargeGovernor(self.battery, self.inverter, guaranteed_hours)

    def tick(self, s: SystemState, dt_hours: float) -> Decision:
        avg_load = self.load.update(s.load_w, dt_hours)
        rt = runtime_hours(self.battery, s.soc, avg_load - s.pv_w, self.inverter.efficiency)
        notes: list[str] = []

        if s.grid is GridState.ONLINE:
            plan = plan_charge(self.battery, s.soc, s.hours_until_outage, s.battery_temp_c,
                               window_length_h=s.grid_window_h)
            notes.append(plan.reason)
            return Decision(plan.mode, plan.current_a, plan.soc_target, plan.cooling,
                            discharge_limit_w=self.inverter.rated_power_w,
                            shed_noncritical=False, runtime_hours=rt, notes=notes)

        gov = self.governor.step(s.soc, s.load_w, s.pv_w)
        if gov.shed_noncritical:
            notes.append(f"3-day reserve reached (limit {gov.limit_w:.0f} W) - "
                         "shedding non-critical circuits")
        pv_charge_a = 0.0
        mode = ChargeMode.IDLE
        if s.pv_w > s.load_w and s.soc < 1.0:
            mode = ChargeMode.SOLAR_ONLY
            pv_charge_a = (s.pv_w - s.load_w) / self.battery.nominal_voltage
            notes.append("solar surplus is charging the battery")
        cooling = CoolingLevel.FANS if s.battery_temp_c > 35 else CoolingLevel.PASSIVE
        return Decision(mode, round(pv_charge_a, 1), 1.0, cooling,
                        discharge_limit_w=gov.limit_w, shed_noncritical=gov.shed_noncritical,
                        runtime_hours=rt, notes=notes)
