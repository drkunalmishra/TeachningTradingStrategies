import pytest
import pandas as pd
import numpy as np
from strategies.implemented.STRAT_031 import generate_signals

@pytest.fixture
def sample_data():
    dates = pd.date_range(start='2020-01-01', periods=100, freq='D')
    np.random.seed(42)
    df = pd.DataFrame({
        'date': dates,
        'open': np.random.uniform(100, 110, 100),
        'high': np.random.uniform(110, 120, 100),
        'low': np.random.uniform(90, 100, 100),
        'close': np.random.uniform(95, 115, 100),
        'volume': np.random.uniform(1000, 5000, 100)
    })
    return df

def test_STRAT_031_columns(sample_data):
    df = generate_signals(sample_data)
    expected_columns = ['date', 'close', 'signal', 'long_entry', 'short_entry', 'exit_signal', 'position_hint']
    for col in expected_columns:
        assert col in df.columns

def test_STRAT_031_no_returns_computed(sample_data):
    df = generate_signals(sample_data)
    assert 'return' not in df.columns.str.lower()
    assert 'pnl' not in df.columns.str.lower()
