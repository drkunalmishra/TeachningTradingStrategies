import pandas as pd
import numpy as np
import pytest
from strategies.implemented.sma_crossover import generate_signals

def test_sma_crossover_returns_required_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=50),
        'close': np.random.randn(50).cumsum() + 100
    })

    result = generate_signals(df, {'fast_period': 5, 'slow_period': 10})

    expected_columns = [
        'date', 'close', 'signal', 'long_entry',
        'short_entry', 'exit_signal', 'position_hint'
    ]
    for col in expected_columns:
        assert col in result.columns

def test_sma_crossover_logic():
    # Construct a deterministic scenario
    # Prices go steadily up, then steadily down
    close_prices = [10, 11, 12, 13, 14, 15, 14, 13, 12, 11, 10, 9]
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=len(close_prices)),
        'close': close_prices
    })

    # Use fast=2, slow=4
    result = generate_signals(df, {'fast_period': 2, 'slow_period': 4})

    # We shouldn't fail and should have signals
    assert result['position_hint'].isin([-1, 0, 1]).all()
    assert result['signal'].isin([-1, 0, 1]).all()

def test_sma_crossover_missing_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=10)
        # Missing 'close'
    })
    with pytest.raises(ValueError):
        generate_signals(df, {})
