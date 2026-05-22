from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum

class TradingMode(str, Enum):
    LONG_ONLY = "long_only"
    SHORT_ONLY = "short_only"
    LONG_SHORT = "long_short"

class PositionSizing(str, Enum):
    ALL_IN = "all_in"  # Use 100% of current equity
    FIXED_FRACTION = "fixed_fraction" # Use a fixed fraction of equity
    FIXED_AMOUNT = "fixed_amount" # Use fixed dollar amount

class BacktestConfig(BaseModel):
    initial_capital: float = Field(10000.0, description="Initial capital for the backtest")
    mode: TradingMode = Field(TradingMode.LONG_SHORT, description="Trading mode")

    transaction_cost: float = Field(0.001, description="Transaction cost as a fraction of trade value (e.g., 0.001 for 0.1%)")
    slippage: float = Field(0.0005, description="Slippage as a fraction of trade value (e.g., 0.0005 for 0.05%)")

    stop_loss: Optional[float] = Field(None, description="Stop loss percentage (e.g., 0.05 for 5%)")
    take_profit: Optional[float] = Field(None, description="Take profit percentage (e.g., 0.10 for 10%)")
    max_holding_period: Optional[int] = Field(None, description="Maximum holding period in bars")

    position_sizing: PositionSizing = Field(PositionSizing.ALL_IN, description="Position sizing method")
    position_size_value: float = Field(1.0, description="Value for position sizing (e.g., fraction or fixed amount)")

    signal_delay: int = Field(1, description="Delay between signal generation and execution (default 1 bar to avoid lookahead bias)")
    benchmark_symbol: Optional[str] = Field(None, description="Symbol to use as benchmark")
