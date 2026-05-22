from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import pandas as pd
import numpy as np

from backtests.engine.config import BacktestConfig
from backtests.engine.backtest_engine import run_backtest

router = APIRouter()

class BacktestRequest(BaseModel):
    config: BacktestConfig
    # In a real app, this would accept a strategy ID and symbol to fetch data.
    # For dummy testing, we'll auto-generate data or expect a minimal spec.
    num_days: int = 100

class BacktestResponse(BaseModel):
    metrics: dict
    caveats: list

@router.post("/run", response_model=BacktestResponse)
def run_dummy_backtest(request: BacktestRequest):
    try:
        # Generate dummy OHLCV data
        dates = pd.date_range(start="2023-01-01", periods=request.num_days, freq="D")
        np.random.seed(42)
        close_prices = 100 * (1 + np.random.randn(request.num_days) * 0.02).cumprod()

        ohlcv = pd.DataFrame({
            "open": close_prices * (1 + np.random.randn(request.num_days) * 0.005),
            "high": close_prices * (1 + abs(np.random.randn(request.num_days) * 0.01)),
            "low": close_prices * (1 - abs(np.random.randn(request.num_days) * 0.01)),
            "close": close_prices,
            "volume": np.random.randint(1000, 10000, size=request.num_days)
        }, index=dates)

        # Generate dummy signals (e.g., simple moving average crossover logic approximation)
        signals = pd.DataFrame(index=dates)
        signals['signal'] = np.random.choice([1, -1, 0], size=request.num_days, p=[0.2, 0.2, 0.6])

        trades_df, equity_curve, daily_returns, metrics, caveats = run_backtest(
            ohlcv=ohlcv,
            signals=signals,
            config=request.config
        )

        return BacktestResponse(metrics=metrics, caveats=caveats)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
