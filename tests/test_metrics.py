import pytest
import pandas as pd
import numpy as np

from backtests.engine.metrics import calculate_metrics

def test_metrics_calculation():
    dates = pd.date_range(start="2023-01-01", periods=10, freq="D")

    # Simple equity curve starting at 1000, ending at 1100
    equity_curve = pd.DataFrame({
        "equity": np.linspace(1000, 1100, 10),
        "position": [0, 1, 1, 1, 0, -1, -1, 0, 0, 0]
    }, index=dates)

    daily_returns = equity_curve['equity'].pct_change().fillna(0)

    trades_df = pd.DataFrame({
        "entry_time": [dates[1], dates[5]],
        "exit_time": [dates[4], dates[7]],
        "entry_price": [100, 150],
        "exit_price": [110, 140],
        "size": [10, 10],
        "direction": ["LONG", "SHORT"],
        "pnl": [100.0, 100.0],
        "pnl_pct": [0.1, 0.066],
        "entry_cost": [0.0, 0.0],
        "exit_cost": [0.0, 0.0]
    })

    metrics = calculate_metrics(equity_curve, trades_df, daily_returns)

    assert metrics["total_return"] == pytest.approx(0.1) # 1100/1000 - 1
    assert metrics["number_of_trades"] == 2
    assert metrics["win_rate"] == 1.0
    assert metrics["profit_factor"] == float('inf') # 0 losses
    assert metrics["exposure"] == 0.5 # 5 out of 10 days in market
    assert metrics["max_drawdown"] == 0.0 # equity strictly increasing
