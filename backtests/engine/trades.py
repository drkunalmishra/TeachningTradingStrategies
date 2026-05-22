import pandas as pd
from typing import Optional

class TradeDirection:
    LONG = 1
    SHORT = -1

class Trade:
    def __init__(self, entry_time: pd.Timestamp, entry_price: float, size: float, direction: int, cost: float = 0.0):
        self.entry_time = entry_time
        self.entry_price = entry_price
        self.size = size
        self.direction = direction

        self.exit_time: Optional[pd.Timestamp] = None
        self.exit_price: Optional[float] = None

        self.entry_cost = cost
        self.exit_cost = 0.0

        self.pnl: Optional[float] = None
        self.pnl_pct: Optional[float] = None
        self.duration: Optional[int] = None
        self.exit_reason: Optional[str] = None

    def close(self, exit_time: pd.Timestamp, exit_price: float, cost: float, reason: str = "signal"):
        self.exit_time = exit_time
        self.exit_price = exit_price
        self.exit_cost = cost
        self.exit_reason = reason

        # Calculate PnL
        if self.direction == TradeDirection.LONG:
            gross_pnl = (self.exit_price - self.entry_price) * self.size
            self.pnl_pct = (self.exit_price / self.entry_price) - 1.0
        else:
            gross_pnl = (self.entry_price - self.exit_price) * self.size
            self.pnl_pct = (self.entry_price / self.exit_price) - 1.0

        self.pnl = gross_pnl - self.entry_cost - self.exit_cost
        self.pnl_pct -= (self.entry_cost + self.exit_cost) / (self.entry_price * self.size)

    def to_dict(self):
        return {
            "entry_time": self.entry_time,
            "exit_time": self.exit_time,
            "entry_price": self.entry_price,
            "exit_price": self.exit_price,
            "size": self.size,
            "direction": "LONG" if self.direction == TradeDirection.LONG else "SHORT",
            "pnl": self.pnl,
            "pnl_pct": self.pnl_pct,
            "entry_cost": self.entry_cost,
            "exit_cost": self.exit_cost,
            "exit_reason": self.exit_reason
        }
