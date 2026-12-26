"""Core data models for the solar energy management system (EMS)."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class GridState(str, Enum):
    ONLINE = "online"
    OUTAGE = "outage"


class ChargeMode(str, Enum):
    IDLE = "idle"            # battery full or no grid
    SOLAR_ONLY = "solar"     # only PV charges the battery
    BALANCED = "balanced"    # long grid window: moderate current, gentle on cells
    FAST = "fast"            # short grid window: max current, max cooling, 80 % cap


class CoolingLevel(int, Enum):
    OFF = 0
    PASSIVE = 1
    FANS = 2
    MAX = 3  # fans + liquid loop at full speed


@dataclass(frozen=True)
class BatteryConfig:
    """Electrical description of the battery pack.

    Defaults describe the generation-2 pack: 14S NMC pouch cells,
    ~51.8 V nominal, ~10 kWh usable.
    """

    series_cells: int = 14
    capacity_ah: float = 200.0
    cell_v_min: float = 3.00
    cell_v_nom: float = 3.70
    cell_v_max: float = 4.20
    max_charge_a: float = 100.0       # 0.5 C - only with active cooling
    balanced_charge_a: float = 60.0   # 0.3 C - default, cool and gentle
    max_discharge_a: float = 150.0    # limited by the upgraded BMS MOSFETs
    reserve_soc: float = 0.08         # never plan below this state of charge
    fast_charge_soc_cap: float = 0.80 # fast mode stops here to limit heat

    @property
    def nominal_voltage(self) -> float:
        return self.series_cells * self.cell_v_nom

    @property
    def energy_wh(self) -> float:
        return self.nominal_voltage * self.capacity_ah

    @property
    def voltage_window(self) -> tuple[float, float]:
        return (self.series_cells * self.cell_v_min, self.series_cells * self.cell_v_max)


@dataclass(frozen=True)
class InverterConfig:
    rated_power_w: float = 5000.0
    efficiency: float = 0.93
    # Stock firmware starts derating far above the real empty point of an NMC
    # pack. After the hardware rework the cut-off follows the BMS instead.
    stock_derate_start_v: float = 48.0
    reworked_cutoff_v: float = 42.0


@dataclass
class SystemState:
    """A single measurement snapshot (one controller tick)."""

    soc: float                      # 0..1
    load_w: float                   # current household consumption
    pv_w: float = 0.0               # current solar production
    grid: GridState = GridState.ONLINE
    battery_temp_c: float = 25.0
    hours_until_outage: float | None = None   # known from the outage schedule
    grid_window_h: float | None = None        # full length of the current grid window
    hours_until_grid: float | None = None


@dataclass
class Decision:
    """What the controller wants the hardware to do during the next tick."""

    charge_mode: ChargeMode
    charge_current_a: float
    soc_target: float
    cooling: CoolingLevel
    discharge_limit_w: float
    shed_noncritical: bool
    runtime_hours: float
    notes: list[str] = field(default_factory=list)
