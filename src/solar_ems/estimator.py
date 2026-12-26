"""Runtime estimation: "how long will the station keep the lights on?"."""
from __future__ import annotations

import math

from .models import BatteryConfig


class LoadEstimator:
    """Exponential moving average of household load.

    Short spikes (kettle, microwave) should not make the runtime forecast jump,
    so the average uses a time constant of about one hour.
    """

    def __init__(self, tau_hours: float = 1.0, initial_w: float = 150.0) -> None:
        if tau_hours <= 0:
            raise ValueError("tau_hours must be positive")
        self.tau_hours = tau_hours
        self.average_w = initial_w

    def update(self, load_w: float, dt_hours: float) -> float:
        if load_w < 0:
            raise ValueError("load cannot be negative")
        alpha = 1.0 - math.exp(-dt_hours / self.tau_hours)
        self.average_w += alpha * (load_w - self.average_w)
        return self.average_w


def usable_energy_wh(battery: BatteryConfig, soc: float) -> float:
    """Energy available above the protected reserve."""
    soc = min(max(soc, 0.0), 1.0)
    return max(0.0, (soc - battery.reserve_soc) * battery.energy_wh)


def runtime_hours(battery: BatteryConfig, soc: float, net_load_w: float,
                  inverter_efficiency: float = 0.93) -> float:
    """Hours until the reserve is reached at a constant net load.

    ``net_load_w`` = household load minus solar production. Returns ``inf``
    when the sun covers everything.
    """
    if net_load_w <= 0:
        return math.inf
    return usable_energy_wh(battery, soc) * inverter_efficiency / net_load_w


def format_runtime(hours: float) -> str:
    if math.isinf(hours):
        return "unlimited (solar surplus)"
    days, rem = divmod(hours, 24)
    if days >= 1:
        return f"{int(days)} d {rem:.0f} h"
    return f"{hours:.1f} h"
