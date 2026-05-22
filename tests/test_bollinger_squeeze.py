import pandas as pd
import numpy as np
import pytest
from strategies.implemented.bollinger_squeeze import generate_signals

def test_bollinger_squeeze_returns_required_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=50),
        'close': np.random.randn(50).cumsum() + 100
    })

    result = generate_signals(df, {'period': 20, 'std_dev': 2.0, 'squeeze_threshold': 0.05})

    expected_columns = [
        'date', 'close', 'signal', 'long_entry',
        'short_entry', 'exit_signal', 'position_hint'
    ]
    for col in expected_columns:
        assert col in result.columns

def test_bollinger_squeeze_logic():
    # Low volatility then big jump
    close_prices = [100, 100.1, 99.9, 100, 100.1, 99.9, 100, 120, 130, 140, 100]
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=len(close_prices)),
        'close': close_prices
    })

    result = generate_signals(df, {'period': 3, 'std_dev': 1.0, 'squeeze_threshold': 0.02})

    assert result['position_hint'].isin([-1, 0, 1]).all()
    assert result['signal'].isin([-1, 0, 1]).all()

def test_bollinger_squeeze_missing_columns():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=10)
    })
    with pytest.raises(ValueError):
        generate_signals(df, {})
