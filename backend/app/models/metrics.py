from typing import Dict, Any, Optional
from pydantic import BaseModel, Field

class Metrics(BaseModel):
    total_return: float = Field(..., description="Total return percentage")
    annualized_return: float = Field(..., description="Annualized return percentage")
    sharpe_ratio: float = Field(..., description="Sharpe ratio")
    sortino_ratio: Optional[float] = Field(None, description="Sortino ratio")
    max_drawdown: float = Field(..., description="Maximum drawdown percentage")
    win_rate: float = Field(..., description="Percentage of winning trades")
    profit_factor: float = Field(..., description="Gross profit divided by gross loss")
    total_trades: int = Field(..., description="Total number of trades executed")
    calmar_ratio: Optional[float] = Field(None, description="Calmar ratio")
    alpha: Optional[float] = Field(None, description="Alpha relative to benchmark")
    beta: Optional[float] = Field(None, description="Beta relative to benchmark")
