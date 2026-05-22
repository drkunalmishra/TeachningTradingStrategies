import pandas as pd
import numpy as np
import pytest
from strategies.implemented.rsi import generate_signals

def test_rsi_returns_required_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=50),
        'close': np.random.randn(50).cumsum() + 100
    })

    result = generate_signals(df, {'rsi_period': 14, 'oversold': 30, 'overbought': 70})

    expected_columns = [
        'date', 'close', 'signal', 'long_entry',
        'short_entry', 'exit_signal', 'position_hint'
    ]
    for col in expected_columns:
        assert col in result.columns

def test_rsi_logic():
    # Make a price that drops hard then bounces hard
    close_prices = [100, 90, 80, 70, 60, 50, 40, 60, 80, 100, 120, 140, 160]
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=len(close_prices)),
        'close': close_prices
    })

    result = generate_signals(df, {'rsi_period': 3, 'oversold': 30, 'overbought': 70})

    assert result['position_hint'].isin([-1, 0, 1]).all()
    assert result['signal'].isin([-1, 0, 1]).all()

def test_rsi_missing_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=10)
    })
    with pytest.raises(ValueError):
        generate_signals(df, {})
