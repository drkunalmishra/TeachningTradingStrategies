import pandas as pd
from typing import List, Optional
from backtests.engine.trades import Trade, TradeDirection

class Portfolio:
    def __init__(self, initial_capital: float):
        self.initial_capital = initial_capital
        self.capital = initial_capital

        self.current_position_size: float = 0.0
        self.current_direction: int = 0
        self.open_trade: Optional[Trade] = None

        self.trades: List[Trade] = []
        self.equity_curve_records = []

    def open_position(self, timestamp: pd.Timestamp, price: float, size: float, direction: int, cost: float):
        self.current_position_size = size
        self.current_direction = direction
        self.open_trade = Trade(entry_time=timestamp, entry_price=price, size=size, direction=direction, cost=cost)
        self.capital -= cost # deduct cost immediately

    def close_position(self, timestamp: pd.Timestamp, price: float, cost: float, reason: str = "signal"):
        if self.open_trade:
            self.open_trade.close(exit_time=timestamp, exit_price=price, cost=cost, reason=reason)
            self.capital += self.open_trade.pnl # PnL already accounts for entry and exit costs
            self.trades.append(self.open_trade)

            self.current_position_size = 0.0
            self.current_direction = 0
            self.open_trade = None

    def update_equity(self, timestamp: pd.Timestamp, current_price: float):
        if self.open_trade:
            # Mark-to-market open position
            if self.current_direction == TradeDirection.LONG:
                unrealized_pnl = (current_price - self.open_trade.entry_price) * self.current_position_size
            else:
                unrealized_pnl = (self.open_trade.entry_price - current_price) * self.current_position_size

            equity = self.capital + unrealized_pnl
        else:
            equity = self.capital

        self.equity_curve_records.append({
            "timestamp": timestamp,
            "equity": equity,
            "position": self.current_direction,
            "capital": self.capital
        })

    def get_equity_curve(self) -> pd.DataFrame:
        if not self.equity_curve_records:
            return pd.DataFrame()
        df = pd.DataFrame(self.equity_curve_records)
        df.set_index("timestamp", inplace=True)
        return df

    def get_trades_df(self) -> pd.DataFrame:
        if not self.trades:
            return pd.DataFrame()
        return pd.DataFrame([t.to_dict() for t in self.trades])
