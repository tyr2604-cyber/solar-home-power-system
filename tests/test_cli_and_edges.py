"""CLI, estimator edge cases and controller branches not covered by the physics tests."""
import csv
import json
import math
import runpy
from pathlib import Path

import pytest

from solar_ems import (
    BatteryConfig,
    ChargeMode,
    EnergyManager,
    GridState,
    LoadEstimator,
    SystemState,
    format_runtime,
)
from solar_ems.__main__ import main
from solar_ems.schedule import OutageSchedule
from solar_ems.simulator import pv_power_w, simulate


def test_cli_status(capsys):
    assert main(["status", "--soc", "0.65", "--load", "180"]) == 0
    out = capsys.readouterr().out
    assert "Runtime:" in out and "10.4 kWh" in out


def test_cli_plan_fast(capsys):
    main(["plan", "--soc", "0.4", "--window", "2"])
    assert capsys.readouterr().out.startswith("FAST: 100.0 A -> 80%")


def test_cli_simulate_writes_csv(tmp_path, capsys):
    path = tmp_path / "week.csv"
    main(["simulate", "--days", "1", "--pattern", "0-4,16-18", "--csv", str(path)])
    rows = list(csv.reader(path.open()))
    assert rows[0] == ["t_h", "soc", "load_w", "pv_w", "grid_on", "mode"]
    assert len(rows) == 1 + 24 * 60
    assert "Minimum SoC" in capsys.readouterr().out


def test_cli_autonomy(capsys):
    main(["autonomy"])
    assert "essential loads" in capsys.readouterr().out


def test_cli_rejects_unknown_command():
    with pytest.raises(SystemExit):
        main(["explode"])


@pytest.mark.parametrize(
    "hours,text", [(math.inf, "unlimited (solar surplus)"), (5.25, "5.2 h"), (49, "2 d 1 h")]
)
def test_format_runtime(hours, text):
    assert format_runtime(hours) == text


def test_load_estimator_validates_input():
    with pytest.raises(ValueError):
        LoadEstimator(tau_hours=0)
    with pytest.raises(ValueError):
        LoadEstimator().update(-1, 0.1)


def test_solar_surplus_charges_battery_during_outage():
    d = EnergyManager().tick(SystemState(soc=0.5, load_w=100, pv_w=900, grid=GridState.OUTAGE), 1 / 60)
    assert d.charge_mode is ChargeMode.SOLAR_ONLY
    assert d.charge_current_a == pytest.approx(800 / BatteryConfig().nominal_voltage, abs=0.05)
    assert math.isinf(d.runtime_hours)


def test_pv_is_zero_at_night_and_peaks_at_noon():
    assert pv_power_w(2.0) == 0.0
    assert pv_power_w(12.0) == pytest.approx(1800 * 0.8)


def test_simulation_is_deterministic():
    sched = OutageSchedule.repeating([(0, 4)], days=1)
    a, b = simulate(sched, 24, seed=1), simulate(sched, 24, seed=1)
    assert a.soc == b.soc


def test_golden_file_for_the_browser_planner_is_current():
    root = Path(__file__).resolve().parent.parent
    golden = runpy.run_path(str(root / "tools" / "site_golden.py"))["golden"]
    committed = json.loads((root / "tests" / "web" / "ems-golden.json").read_text())
    assert committed == json.loads(json.dumps(golden()))
