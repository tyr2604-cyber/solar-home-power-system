import math

import pytest

from solar_ems import (
    BatteryConfig,
    ChargeMode,
    CoolingLevel,
    DischargeGovernor,
    EnergyManager,
    GridState,
    InverterConfig,
    LoadEstimator,
    OutageSchedule,
    SystemState,
    Window,
    plan_charge,
    runtime_hours,
    usable_energy_wh,
)
from solar_ems.simulator import autonomy_days, simulate

BAT = BatteryConfig()


def test_battery_geometry():
    assert BAT.nominal_voltage == pytest.approx(51.8)
    assert BAT.energy_wh == pytest.approx(10360)
    assert BAT.voltage_window == pytest.approx((42.0, 58.8))


def test_reworked_inverter_cutoff_matches_pack_empty_voltage():
    inv = InverterConfig()
    assert inv.reworked_cutoff_v == pytest.approx(BAT.voltage_window[0])
    assert inv.stock_derate_start_v > BAT.voltage_window[0]


def test_usable_energy_respects_reserve():
    assert usable_energy_wh(BAT, BAT.reserve_soc) == 0
    assert usable_energy_wh(BAT, 1.0) == pytest.approx((1 - BAT.reserve_soc) * BAT.energy_wh)


def test_runtime_infinite_with_solar_surplus():
    assert math.isinf(runtime_hours(BAT, 0.5, -100))


def test_runtime_scales_inversely_with_load():
    assert runtime_hours(BAT, 1.0, 100) == pytest.approx(2 * runtime_hours(BAT, 1.0, 200))


def test_load_estimator_smooths_spikes():
    est = LoadEstimator(tau_hours=1.0, initial_w=100)
    est.update(2000, dt_hours=1 / 60)  # one minute kettle
    assert est.average_w < 140


@pytest.mark.parametrize("window,mode,target", [
    (4.0, ChargeMode.BALANCED, 1.0),
    (2.0, ChargeMode.FAST, 0.80),
])
def test_charge_mode_follows_window_length(window, mode, target):
    p = plan_charge(BAT, 0.3, window)
    assert p.mode is mode
    assert p.soc_target == target


def test_fast_charge_uses_max_current_and_cooling():
    p = plan_charge(BAT, 0.3, 2.0)
    assert p.current_a == BAT.max_charge_a
    assert p.cooling is CoolingLevel.MAX


def test_balanced_charge_is_gentler_than_fast():
    assert plan_charge(BAT, 0.3, 4.0).current_a < plan_charge(BAT, 0.3, 2.0).current_a


def test_fast_charge_stops_at_80_percent():
    assert plan_charge(BAT, 0.81, 2.0).mode is ChargeMode.IDLE


def test_hot_battery_is_not_charged():
    p = plan_charge(BAT, 0.3, 2.0, battery_temp_c=47)
    assert p.current_a == 0 and p.cooling is CoolingLevel.MAX


def test_freezing_battery_is_not_charged():
    assert plan_charge(BAT, 0.3, 4.0, battery_temp_c=-2).current_a == 0


def test_thermal_derating():
    assert plan_charge(BAT, 0.3, 2.0, battery_temp_c=40).current_a < BAT.max_charge_a


def test_governor_gives_full_power_while_free_energy_exists():
    gov = DischargeGovernor(BAT, InverterConfig())
    r = gov.step(1.0, 2000)
    assert not r.shed_noncritical
    assert r.limit_w >= 2000


def test_governor_protects_three_day_reserve():
    gov = DischargeGovernor(BAT, InverterConfig(), guaranteed_hours=72, critical_load_w=90)
    low_soc = BAT.reserve_soc + gov.protected_wh / BAT.energy_wh - 0.01
    r = gov.step(low_soc, 2000)
    assert r.shed_noncritical
    assert r.limit_w == pytest.approx(gov.critical_peak_w)
    # the reserve really covers 72 h of the critical load
    hours = gov.protected_wh * InverterConfig().efficiency / gov.critical_load_w
    assert hours == pytest.approx(72)


def test_governor_ramps_smoothly():
    gov = DischargeGovernor(BAT, InverterConfig())
    edge = BAT.reserve_soc + (gov.protected_wh + gov.ramp_wh / 2) / BAT.energy_wh
    r = gov.step(edge, 3000)
    assert gov.critical_peak_w < r.limit_w < gov.hardware_limit_w()


def test_schedule_queries():
    s = OutageSchedule.repeating([(0, 4), (8, 10)], days=2)
    assert s.grid_on(1) and not s.grid_on(5)
    assert s.hours_until_outage(9) == pytest.approx(1)
    assert s.hours_until_grid(5) == pytest.approx(3)
    assert s.current_window(25) == Window(24, 28)


def test_schedule_rejects_overlap():
    with pytest.raises(ValueError):
        OutageSchedule([Window(0, 4), Window(3, 6)])


def test_manager_switches_strategy_with_grid():
    em = EnergyManager()
    on = em.tick(SystemState(soc=0.4, load_w=200, grid=GridState.ONLINE, hours_until_outage=2), 1 / 60)
    off = em.tick(SystemState(soc=0.4, load_w=200, grid=GridState.OUTAGE), 1 / 60)
    assert on.charge_mode is ChargeMode.FAST
    assert off.charge_mode is ChargeMode.IDLE and off.runtime_hours > 0


def test_week_with_blackouts_never_runs_dry():
    sched = OutageSchedule.repeating([(0, 4), (8, 10), (16, 20)], days=7)
    r = simulate(sched, 24 * 7, pv_peak_w=0)  # worst case: no sun at all
    assert r.min_soc > BAT.reserve_soc
    demand_wh = sum(r.load_w) / 60
    assert r.unserved_wh < 0.01 * demand_wh  # only big appliances, only near the reserve
    assert r.hours_on_battery == pytest.approx(7 * 14, abs=0.1)


def test_autonomy_is_about_five_days():
    assert 4.5 <= autonomy_days() <= 5.5


def test_strategy_uses_full_window_not_time_left():
    # 4 h window with only 1 h left must stay BALANCED (no surprise switch to fast mode)
    p = plan_charge(BAT, 0.5, 1.0, window_length_h=4.0)
    assert p.mode is ChargeMode.BALANCED
    assert p.current_a == BAT.balanced_charge_a
