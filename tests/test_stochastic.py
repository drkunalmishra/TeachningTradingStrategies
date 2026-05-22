import pandas as pd
import numpy as np
import pytest
from strategies.implemented.stochastic import generate_signals

def test_stochastic_returns_required_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=50),
        'high': np.random.randn(50).cumsum() + 105,
        'low': np.random.randn(50).cumsum() + 95,
        'close': np.random.randn(50).cumsum() + 100
    })

    result = generate_signals(df, {'k_period': 14, 'd_period': 3, 'oversold': 20, 'overbought': 80})

    expected_columns = [
        'date', 'close', 'signal', 'long_entry',
        'short_entry', 'exit_signal', 'position_hint'
    ]
    for col in expected_columns:
        assert col in result.columns

def test_stochastic_logic():
    close_prices = [100, 90, 80, 70, 60, 50, 40, 60, 80, 100, 120, 140, 160]
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=len(close_prices)),
        'high': [p + 5 for p in close_prices],
        'low': [p - 5 for p in close_prices],
        'close': close_prices
    })

    result = generate_signals(df, {'k_period': 3, 'd_period': 2, 'oversold': 20, 'overbought': 80})

    assert result['position_hint'].isin([-1, 0, 1]).all()
    assert result['signal'].isin([-1, 0, 1]).all()

def test_stochastic_missing_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=10),
        'close': [1] * 10
        # Missing high and low
    })
    with pytest.raises(ValueError):
        generate_signals(df, {})
