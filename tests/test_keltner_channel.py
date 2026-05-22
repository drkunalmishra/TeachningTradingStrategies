import pandas as pd
import numpy as np
import pytest
from strategies.implemented.keltner_channel import generate_signals

def test_keltner_channel_returns_required_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=50),
        'high': np.random.randn(50).cumsum() + 105,
        'low': np.random.randn(50).cumsum() + 95,
        'close': np.random.randn(50).cumsum() + 100
    })

    result = generate_signals(df, {'period': 20, 'atr_period': 10, 'multiplier': 2.0})

    expected_columns = [
        'date', 'close', 'signal', 'long_entry',
        'short_entry', 'exit_signal', 'position_hint'
    ]
    for col in expected_columns:
        assert col in result.columns

def test_keltner_channel_logic():
    close_prices = [100, 100, 100, 100, 150, 150, 150, 50, 50, 50, 100]
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=len(close_prices)),
        'high': [p + 2 for p in close_prices],
        'low': [p - 2 for p in close_prices],
        'close': close_prices
    })

    result = generate_signals(df, {'period': 3, 'atr_period': 3, 'multiplier': 1.0})

    assert result['position_hint'].isin([-1, 0, 1]).all()
    assert result['signal'].isin([-1, 0, 1]).all()

def test_keltner_channel_missing_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=10),
        'close': [1] * 10
    })
    with pytest.raises(ValueError):
        generate_signals(df, {})
