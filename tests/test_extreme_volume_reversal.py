import pytest
import pandas as pd
import numpy as np
from strategies.implemented.extreme_volume_reversal import generate_signals

@pytest.fixture
def dummy_data():
    dates = pd.date_range(start="2020-01-01", periods=300, freq="D")
    np.random.seed(42)
    close = np.cumsum(np.random.randn(300)) + 100
    df = pd.DataFrame({
        "date": dates,
        "open": close + np.random.randn(300)*0.5,
        "high": close + np.abs(np.random.randn(300)),
        "low": close - np.abs(np.random.randn(300)),
        "close": close,
        "volume": np.random.randint(1000, 10000, size=300)
    })
    return df

def test_generate_signals(dummy_data):
    result = generate_signals(dummy_data)

    # Check required columns
    required_cols = ['date', 'close', 'signal', 'long_entry', 'short_entry', 'exit_signal', 'position_hint']
    for col in required_cols:
        assert col in result.columns, f"Missing column: {col}"

    # Check types
    assert pd.api.types.is_bool_dtype(result['long_entry'])
    assert pd.api.types.is_bool_dtype(result['short_entry'])
    assert pd.api.types.is_bool_dtype(result['exit_signal'])

    # Check signal values
    assert result['signal'].isin([-1, 0, 1]).all()
    assert result['position_hint'].isin([-1, 0, 1]).all()

    # Ensure no look-ahead bias in return object length
    assert len(result) == len(dummy_data)
