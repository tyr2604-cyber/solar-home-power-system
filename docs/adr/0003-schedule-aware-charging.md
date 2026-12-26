# 3. Choose the charging strategy from the full grid-window length

**Status:** accepted (revised after a simulator finding)

## Context
The outage schedule is published in advance. Short windows (2 h) need fast charging; long windows (4 h) allow gentle charging.

## Decision
- Window ≥ 2.5 h → BALANCED: just enough current to finish in the window (≤ 0.3 C), up to 100 %.
- Window < 2.5 h → FAST: 0.5 C, maximum cooling, stop at 80 % (the last 20 % is slow and hot).
- The strategy is chosen from the **full window length** in the schedule, not from the time left.

## Consequences
The first version used the time left; near the end of every 4 h window it switched to FAST. The simulator exposed it and `test_strategy_uses_full_window_not_time_left` now prevents a regression.
