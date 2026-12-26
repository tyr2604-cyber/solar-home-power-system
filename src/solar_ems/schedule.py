"""Outage schedule: when is the grid on, when is it off."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Window:
    start_h: float  # hours since midnight of day 0
    end_h: float

    @property
    def length_h(self) -> float:
        return self.end_h - self.start_h

    def contains(self, t_h: float) -> bool:
        return self.start_h <= t_h < self.end_h


class OutageSchedule:
    """List of grid-ON windows; everything else is an outage."""

    def __init__(self, grid_windows: list[Window]) -> None:
        self.windows = sorted(grid_windows, key=lambda w: w.start_h)
        for a, b in zip(self.windows, self.windows[1:], strict=False):
            if b.start_h < a.end_h:
                raise ValueError("grid windows overlap")

    @classmethod
    def repeating(cls, pattern: list[tuple[float, float]], days: int) -> OutageSchedule:
        """Build a schedule from a daily pattern of (start, end) hours."""
        out = [Window(d * 24 + s, d * 24 + e) for d in range(days) for s, e in pattern]
        return cls(out)

    def grid_on(self, t_h: float) -> bool:
        return any(w.contains(t_h) for w in self.windows)

    def current_window(self, t_h: float) -> Window | None:
        return next((w for w in self.windows if w.contains(t_h)), None)

    def hours_until_outage(self, t_h: float) -> float | None:
        w = self.current_window(t_h)
        return None if w is None else w.end_h - t_h

    def hours_until_grid(self, t_h: float) -> float | None:
        nxt = next((w for w in self.windows if w.start_h > t_h), None)
        return None if nxt is None else nxt.start_h - t_h
