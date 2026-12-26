**English** · [Deutsch](../de/software.md) · [← Back to README](../../README.md)

# Software: the energy manager

`src/solar_ems` is a small, dependency-free Python package. Each control tick takes a measurement snapshot (`SystemState`) and returns a `Decision` for the hardware: charge mode, charge current, SoC target, cooling level, discharge limit and whether to shed non-critical circuits.

```text
SystemState ──► EnergyManager.tick() ──► Decision
                 │
                 ├─ LoadEstimator      smooth the load, forecast runtime
                 ├─ plan_charge()      grid on: pick BALANCED / FAST / IDLE
                 └─ DischargeGovernor  grid off: protect the 3-day reserve
```

## 1. Runtime forecast (`estimator.py`)

Short spikes (kettle, microwave) must not make the forecast jump. The load is smoothed with an exponential moving average whose time constant is about one hour:

```
avg ← avg + (1 − e^(−Δt/τ)) · (load − avg)        τ ≈ 1 h
runtime_h = (SoC − reserve) · E_battery · η_inverter / (avg_load − PV)
```

The result is shown as `4 d 21 h` and becomes "unlimited" when solar covers the load.

## 2. The 3-day reserve (`discharge.py`)

The battery is split into two virtual parts:

| Part | Size | Used for |
|---|---|---|
| **protected reserve** | `critical_load × 72 h / η` (≈ 7 kWh at 90 W) | fridge, router, lights: always |
| **free energy** | everything above | anything, up to the hardware limit |

While free energy is available, big appliances get full power. As it runs out, the output limit **ramps smoothly** down to the critical peak load and non-critical circuits are shed. A load spike therefore **can never eat into the three-day reserve**.

## 3. Outage-aware charging (`charging.py`)

The outage schedule is published in advance, so the EMS knows the **full length** of the current grid window:

| Window | Mode | Current | Target | Cooling |
|---|---|---|---|---|
| ≥ 2.5 h | **BALANCED** | just enough to finish in the window (≤ 0.3 C) | 100 % | passive / fans |
| < 2.5 h | **FAST** | maximum (0.5 C) | **80 %** | **fans + liquid, max** |

Why stop at 80 % in FAST mode? The last 20 % of a Li-ion charge is the slow constant-voltage phase and produces the most heat. In a short window it is better to reliably reach 80 % than to cook the cells chasing 100 %.

Thermal rules apply in every mode: derating from 35 °C, **pause at 45 °C**, **no charging below 0 °C**.

> A bug found by the simulator: the first version picked the strategy from the time *left* in the window. At the end of a 4 h window that looked like a "short window" and switched to FAST mode. The fix uses the full window length from the schedule, and a regression test keeps it fixed (`test_strategy_uses_full_window_not_time_left`).

## 4. Simulator (`simulator.py`)

Minute-by-minute model of the battery, PV (sine-shaped day, real-world derate), a synthetic apartment load (fridge duty cycle, lights, devices, kettle peaks, random spikes) and the grid schedule. It is used for:

- the charts in the documentation (`tools/make_charts.py`)
- regression tests, for example *"a week of blackouts with no sun never runs the battery below the reserve"*
- the autonomy figure: **4.9 days** at ~75 W essential load with no grid and no sun

## 5. Quality

- 35 pytest tests at 99 % line coverage: physics, charge strategy, thermal limits, governor, schedule, CLI, end-to-end weeks
- `mypy --strict` clean, the package ships `py.typed`
- 10 Playwright browser tests for the website (desktop + mobile)
- `ruff` lint (pyflakes, bugbear, pyupgrade, isort)
- GitHub Actions CI on Python 3.10, 3.11 and 3.12
- Typed dataclasses, no runtime dependencies
