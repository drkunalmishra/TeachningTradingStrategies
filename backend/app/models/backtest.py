from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field

class BacktestConfig(BaseModel):
    id: str = Field(..., description="Unique identifier for the backtest config")
    strategy_id: str = Field(..., description="ID of the strategy to backtest")
    market_id: str = Field(..., description="ID of the market to backtest on")
    start_date: str = Field(..., description="Start date of the backtest (YYYY-MM-DD)")
    end_date: str = Field(..., description="End date of the backtest (YYYY-MM-DD)")
    initial_capital: float = Field(..., description="Initial capital for the backtest")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="Strategy parameters for this backtest")
    transaction_costs: float = Field(default=0.0, description="Transaction costs per trade")
    slippage: float = Field(default=0.0, description="Slippage assumption")
