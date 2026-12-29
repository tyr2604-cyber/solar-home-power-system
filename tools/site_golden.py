"""Write tests/web/ems-golden.json: reference results of the Python package for the browser port."""
import json
from pathlib import Path

from solar_ems.charging import plan_charge
from solar_ems.discharge import DischargeGovernor
from solar_ems.estimator import runtime_hours
from solar_ems.models import BatteryConfig, ChargeMode, CoolingLevel, InverterConfig
from solar_ems.simulator import pv_power_w

OUT = Path(__file__).resolve().parent.parent / "tests" / "web" / "ems-golden.json"
COOLING = {CoolingLevel.PASSIVE: "passive", CoolingLevel.FANS: "fans", CoolingLevel.MAX: "max"}


def golden() -> dict[str, list[dict[str, object]]]:
    bat = BatteryConfig()
    governor = DischargeGovernor(bat, InverterConfig())
    socs = [0.05, 0.08, 0.3, 0.5, 0.62, 0.8, 0.95, 1.0]
    plans = []
    for soc in socs:
        for window in (1.0, 2.0, 2.5, 4.0, 8.0):
            p = plan_charge(bat, soc, window)
            mode = "idle" if p.mode is ChargeMode.IDLE else p.mode.value
            plans.append({"soc": soc, "window": window, "mode": mode, "currentA": p.current_a,
                          "target": p.soc_target, "cooling": COOLING[p.cooling]})
    return {
        "runtime": [{"soc": s, "load": w, "hours": runtime_hours(bat, s, w)} for s in socs for w in (60, 182, 900)],
        "plan": plans,
        "limit": [{"soc": s, "watts": governor.step(s, 100).limit_w} for s in socs],
        "pv": [{"hour": h, "watts": pv_power_w(h, 1800)} for h in (0, 7, 8.5, 12, 16, 20)],
    }


if __name__ == "__main__":
    OUT.write_text(json.dumps(golden(), indent=1) + "\n")
    print(f"Wrote {OUT}")
