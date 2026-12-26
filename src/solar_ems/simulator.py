"""Discrete-time simulation of the station: battery + PV + grid schedule + household.

Used for the autonomy figures in the documentation and for regression tests of
the control logic. All profiles are synthetic and deterministic (seeded).
"""
from __future__ import annotations

import csv
import math
import random
from dataclasses import dataclass, field

from .controller import EnergyManager
from .models import GridState, SystemState
from .schedule import OutageSchedule


def household_load_w(t_h: float, rng: random.Random, essentials_only: bool = False) -> float:
    """Synthetic apartment load profile in watts."""
    hour = t_h % 24
    fridge = 110.0 if (t_h * 60) % 45 < 15 else 3.0          # compressor duty cycle ~33 %
    router = 12.0
    standby = 8.0
    lights = 20.0 if 18 <= hour < 23 or 6 <= hour < 8 else 0.0
    devices = 15.0 if 8 <= hour < 23 else 3.0                 # phones, laptop
    base = fridge + router + standby + lights + devices
    if essentials_only:
        return base
    extra = 0.0
    if 7 <= hour < 7.25 or 19 <= hour < 19.25:
        extra += 1800.0   # kettle / cooking
    if 19 <= hour < 22:
        extra += 120.0    # TV
    if rng.random() < 0.01:
        extra += 1500.0   # random spike
    return base + extra


def pv_power_w(t_h: float, peak_w: float = 1800.0, sunrise: float = 7.0,
               sunset: float = 17.0, weather: float = 1.0) -> float:
    hour = t_h % 24
    if not sunrise < hour < sunset:
        return 0.0
    x = (hour - sunrise) / (sunset - sunrise)
    shape: float = math.sin(math.pi * x) ** 1.3
    return peak_w * 0.8 * weather * shape  # 0.8 = real-world derate


@dataclass
class SimResult:
    t_h: list[float] = field(default_factory=list)
    soc: list[float] = field(default_factory=list)
    load_w: list[float] = field(default_factory=list)
    pv_w: list[float] = field(default_factory=list)
    grid: list[bool] = field(default_factory=list)
    mode: list[str] = field(default_factory=list)
    unserved_wh: float = 0.0
    hours_on_battery: float = 0.0

    @property
    def min_soc(self) -> float:
        return min(self.soc) if self.soc else 0.0

    def to_csv(self, path: str) -> None:
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["t_h", "soc", "load_w", "pv_w", "grid_on", "mode"])
            for row in zip(self.t_h, self.soc, self.load_w, self.pv_w, self.grid, self.mode, strict=True):
                w.writerow([f"{row[0]:.3f}", f"{row[1]:.4f}", f"{row[2]:.1f}",
                            f"{row[3]:.1f}", int(row[4]), row[5]])


def simulate(schedule: OutageSchedule | None, hours: float, soc0: float = 1.0,
             pv_peak_w: float = 1800.0, essentials_only: bool = False,
             dt_h: float = 1 / 60, seed: int = 7, manager: EnergyManager | None = None,
             stop_at_reserve: bool = False) -> SimResult:
    em = manager or EnergyManager()
    bat, inv = em.battery, em.inverter
    rng = random.Random(seed)
    res = SimResult()
    soc = soc0
    steps = int(hours / dt_h)
    for i in range(steps):
        t = i * dt_h
        grid_on = schedule.grid_on(t) if schedule else False
        load = household_load_w(t, rng, essentials_only)
        pv = pv_power_w(t, pv_peak_w) if pv_peak_w > 0 else 0.0
        window = schedule.current_window(t) if schedule else None
        state = SystemState(
            soc=soc, load_w=load, pv_w=pv,
            grid=GridState.ONLINE if grid_on else GridState.OUTAGE,
            hours_until_outage=window.end_h - t if window else None,
            grid_window_h=window.length_h if window else None,
        )
        d = em.tick(state, dt_h)
        if grid_on:
            # grid feeds the house; battery takes the planned charge current + PV
            if d.charge_current_a > 0:
                grid_wh = d.charge_current_a * bat.nominal_voltage * dt_h
                soc = min(d.soc_target, soc + grid_wh / bat.energy_wh)
            soc = min(1.0, soc + pv * dt_h * 0.95 / bat.energy_wh)
        else:
            res.hours_on_battery += dt_h
            served = min(load, d.discharge_limit_w)
            res.unserved_wh += (load - served) * dt_h
            net_wh = (served - pv) * dt_h
            if net_wh > 0:
                soc -= net_wh / inv.efficiency / bat.energy_wh
            else:
                soc = min(1.0, soc - net_wh * 0.95 / bat.energy_wh)
            soc = max(soc, 0.0)
        res.t_h.append(t); res.soc.append(soc); res.load_w.append(load)
        res.pv_w.append(pv); res.grid.append(grid_on); res.mode.append(d.charge_mode.value)
        if stop_at_reserve and soc <= bat.reserve_soc:
            break
    return res


def autonomy_days(essentials_only: bool = True, pv_peak_w: float = 0.0) -> float:
    """Days from 100 % to the reserve with no grid at all (and optionally no sun)."""
    r = simulate(None, hours=24 * 14, essentials_only=essentials_only,
                 pv_peak_w=pv_peak_w, stop_at_reserve=True)
    return r.t_h[-1] / 24
