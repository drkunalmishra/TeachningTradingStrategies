import pandas as pd
import numpy as np
import pytest
from strategies.implemented.bollinger_reversion import generate_signals

def test_bollinger_reversion_returns_required_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=50),
        'close': np.random.randn(50).cumsum() + 100
    })

    result = generate_signals(df, {'period': 20, 'std_dev': 2.0})

    expected_columns = [
        'date', 'close', 'signal', 'long_entry',
        'short_entry', 'exit_signal', 'position_hint'
    ]
    for col in expected_columns:
        assert col in result.columns

def test_bollinger_reversion_logic():
    close_prices = [100, 100, 100, 100, 50, 100, 100, 100, 150, 100, 100]
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=len(close_prices)),
        'close': close_prices
    })

    result = generate_signals(df, {'period': 3, 'std_dev': 1.0})

    assert result['position_hint'].isin([-1, 0, 1]).all()
    assert result['signal'].isin([-1, 0, 1]).all()

def test_bollinger_reversion_missing_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=10)
    })
    with pytest.raises(ValueError):
        generate_signals(df, {})
