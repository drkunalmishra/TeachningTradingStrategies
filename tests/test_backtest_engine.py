import pytest
import pandas as pd
import numpy as np

from backtests.engine.config import BacktestConfig, TradingMode, PositionSizing
from backtests.engine.backtest_engine import run_backtest

def create_dummy_data():
    dates = pd.date_range(start="2023-01-01", periods=10, freq="D")

    # Prices simply go up by 10 each day: 100, 110, 120...
    close_prices = np.linspace(100, 190, 10)
    ohlcv = pd.DataFrame({
        "open": close_prices - 2,
        "high": close_prices + 5,
        "low": close_prices - 5,
        "close": close_prices,
        "volume": 1000
    }, index=dates)

    signals = pd.DataFrame(index=dates)
    # Signal 1 at index 1 means entry at index 1 + delay. Default delay is 1, so entry at index 2
    signals['signal'] = np.nan
    signals.iloc[0, 0] = 0
    signals.iloc[1, 0] = 1 # Long signal on day 1
    signals.iloc[5, 0] = -1 # Short signal on day 5 (closes long)
    signals.iloc[8, 0] = 0 # Flat signal on day 8 (closes short)
    signals['signal'] = signals['signal'].ffill()

    return ohlcv, signals

def test_engine_basic_long_short():
    ohlcv, signals = create_dummy_data()

    # zero costs to test pure math
    config = BacktestConfig(
        initial_capital=1000.0,
        mode=TradingMode.LONG_SHORT,
        transaction_cost=0.0,
        slippage=0.0,
        position_sizing=PositionSizing.FIXED_AMOUNT,
        position_size_value=1000.0,
        signal_delay=1
    )

    trades_df, equity_curve, daily_returns, metrics, caveats = run_backtest(ohlcv, signals, config)

    assert not trades_df.empty
    assert len(trades_df) == 2 # 1 long trade, 1 short trade

    # Trade 1 (Long): signal on day 1 (idx 1), executed day 2 (idx 2) at close=120.
    # Signal changes day 5 (idx 5) to -1. The target position becomes -1 on day 6 (idx 6, signal delay=1).
    # In backtest_engine.py, signal changes are evaluated AT the bar where target_dir != current_dir.
    # At day 6 (idx 6), target is -1, current is 1. We exit at the close of day 6 which is 160.
    t1 = trades_df.iloc[0]
    assert t1['direction'] == "LONG"
    assert t1['entry_price'] == 120.0
    assert t1['exit_price'] == 160.0
    assert t1['pnl'] > 0

    # Trade 2 (Short): executed day 6 at close=160.
    # Signal changes day 8, executed day 9 at close=190.
    t2 = trades_df.iloc[1]
    assert t2['direction'] == "SHORT"
    assert t2['entry_price'] == 160.0
    assert t2['exit_price'] == 190.0
    assert t2['pnl'] < 0 # Shorting an uptrending asset

    # Check shift is correctly applied
    assert 'position_shifted' not in caveats # Ensure caveat runs
    assert metrics["number_of_trades"] == 2

def test_engine_long_only_mode():
    ohlcv, signals = create_dummy_data()
    config = BacktestConfig(
        initial_capital=1000.0,
        mode=TradingMode.LONG_ONLY,
        transaction_cost=0.0,
        slippage=0.0,
        position_sizing=PositionSizing.FIXED_AMOUNT,
        position_size_value=1000.0,
        signal_delay=1
    )

    trades_df, _, _, metrics, _ = run_backtest(ohlcv, signals, config)

    # Only 1 trade should execute
    assert len(trades_df) == 1
    assert trades_df.iloc[0]['direction'] == "LONG"

def test_stop_loss():
    ohlcv, signals = create_dummy_data()
    # Long at 120 (day 2). SL 5%. 120 * 0.95 = 114.
    # Day 2 low = 115. Day 3 low = 125. Wait, we need a setup that hits SL.
    # Override low for day 3
    ohlcv.loc[ohlcv.index[3], 'low'] = 110

    config = BacktestConfig(
        initial_capital=1000.0,
        mode=TradingMode.LONG_ONLY,
        transaction_cost=0.0,
        slippage=0.0,
        stop_loss=0.05,
        position_sizing=PositionSizing.FIXED_AMOUNT,
        position_size_value=1000.0,
        signal_delay=1
    )

    trades_df, _, _, _, _ = run_backtest(ohlcv, signals, config)

    assert len(trades_df) == 1
    t1 = trades_df.iloc[0]
    assert t1['exit_reason'] == "stop_loss"
    assert t1['exit_price'] == 120.0 * 0.95

def test_take_profit():
    ohlcv, signals = create_dummy_data()
    # Long at 120 (day 2). TP 10%. 120 * 1.10 = 132.
    # Day 3 high = 135 (130 close + 5). Hits TP!

    config = BacktestConfig(
        initial_capital=1000.0,
        mode=TradingMode.LONG_ONLY,
        transaction_cost=0.0,
        slippage=0.0,
        take_profit=0.10,
        position_sizing=PositionSizing.FIXED_AMOUNT,
        position_size_value=1000.0,
        signal_delay=1
    )

    trades_df, _, _, _, _ = run_backtest(ohlcv, signals, config)

    assert len(trades_df) == 1
    t1 = trades_df.iloc[0]
    assert t1['exit_reason'] == "take_profit"
    assert t1['exit_price'] == 120.0 * 1.10
