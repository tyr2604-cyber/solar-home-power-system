"""solar_ems - energy management for a home solar power station with battery backup."""
from .charging import ChargePlan, plan_charge
from .controller import EnergyManager
from .discharge import DischargeGovernor
from .estimator import LoadEstimator, format_runtime, runtime_hours, usable_energy_wh
from .models import BatteryConfig, ChargeMode, CoolingLevel, Decision, GridState, InverterConfig, SystemState
from .schedule import OutageSchedule, Window

__version__ = "2.2.0"
__author__ = "tyr2604-cyber"

__all__ = [
    "BatteryConfig", "ChargeMode", "ChargePlan", "CoolingLevel", "Decision",
    "DischargeGovernor", "EnergyManager", "GridState", "InverterConfig",
    "LoadEstimator", "OutageSchedule", "SystemState", "Window",
    "format_runtime", "plan_charge", "runtime_hours", "usable_energy_wh",
]
