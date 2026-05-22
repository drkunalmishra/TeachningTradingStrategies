import pandas as pd
import numpy as np
import pytest
from strategies.implemented.macd import generate_signals

def test_macd_returns_required_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=50),
        'close': np.random.randn(50).cumsum() + 100
    })

    result = generate_signals(df, {'fast_period': 12, 'slow_period': 26, 'signal_period': 9})

    expected_columns = [
        'date', 'close', 'signal', 'long_entry',
        'short_entry', 'exit_signal', 'position_hint'
    ]
    for col in expected_columns:
        assert col in result.columns

def test_macd_logic():
    close_prices = [10, 11, 12, 13, 14, 15, 14, 13, 12, 11, 10, 9]
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=len(close_prices)),
        'close': close_prices
    })

    result = generate_signals(df, {'fast_period': 3, 'slow_period': 6, 'signal_period': 3})

    assert result['position_hint'].isin([-1, 0, 1]).all()
    assert result['signal'].isin([-1, 0, 1]).all()

def test_macd_missing_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=10)
    })
    with pytest.raises(ValueError):
        generate_signals(df, {})
