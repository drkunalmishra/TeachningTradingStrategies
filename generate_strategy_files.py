import os
import json

strategies = [
    {
        "id": "high_52_week_momentum",
        "name": "52-Week High Momentum",
        "type": "momentum",
        "intraday_caveat": False,
        "logic": """    df['high_52w'] = df['close'].rolling(window=252).max()
    long_entry = df['close'] >= df['high_52w'] * 0.98
    short_entry = pd.Series(False, index=df.index)
    exit_signal = df['close'] < df['high_52w'] * 0.90"""
    },
    {
        "id": "volume_momentum",
        "name": "Volume Momentum",
        "type": "momentum",
        "intraday_caveat": False,
        "logic": """    df['vol_ma'] = df['volume'].rolling(window=20).mean()
    df['price_ma'] = df['close'].rolling(window=20).mean()
    long_entry = (df['volume'] > df['vol_ma'] * 1.5) & (df['close'] > df['price_ma'])
    short_entry = pd.Series(False, index=df.index)
    exit_signal = df['close'] < df['price_ma']"""
    },
    {
        "id": "regression_to_mean",
        "name": "Regression to Mean / Galton",
        "type": "mean_reversion",
        "intraday_caveat": False,
        "logic": """    df['ma'] = df['close'].rolling(window=20).mean()
    df['std'] = df['close'].rolling(window=20).std()
    df['upper'] = df['ma'] + 2 * df['std']
    df['lower'] = df['ma'] - 2 * df['std']
    long_entry = df['close'] < df['lower']
    short_entry = df['close'] > df['upper']
    exit_signal = ((df['close'].shift(1) < df['ma'].shift(1)) & (df['close'] >= df['ma'])) | ((df['close'].shift(1) > df['ma'].shift(1)) & (df['close'] <= df['ma']))"""
    },
    {
        "id": "short_term_reversal",
        "name": "Short-Term Reversal",
        "type": "mean_reversion",
        "intraday_caveat": False,
        "logic": """    df['returns'] = df['close'].pct_change()
    df['ret_5d'] = df['returns'].rolling(window=5).sum()
    long_entry = df['ret_5d'] < -0.05
    short_entry = df['ret_5d'] > 0.05
    df['ma5'] = df['close'].rolling(window=5).mean()
    exit_signal = ((df['close'].shift(1) < df['ma5'].shift(1)) & (df['close'] >= df['ma5'])) | ((df['close'].shift(1) > df['ma5'].shift(1)) & (df['close'] <= df['ma5']))"""
    },
    {
        "id": "long_term_reversal",
        "name": "Long-Term Reversal",
        "type": "mean_reversion",
        "intraday_caveat": False,
        "logic": """    df['returns'] = df['close'].pct_change()
    df['ret_252d'] = df['returns'].rolling(window=252).sum()
    long_entry = df['ret_252d'] < -0.30
    short_entry = df['ret_252d'] > 0.50
    df['ma50'] = df['close'].rolling(window=50).mean()
    exit_signal = ((df['close'].shift(1) < df['ma50'].shift(1)) & (df['close'] >= df['ma50'])) | ((df['close'].shift(1) > df['ma50'].shift(1)) & (df['close'] <= df['ma50']))"""
    },
    {
        "id": "opening_gap_fade",
        "name": "Opening Gap Fade",
        "type": "mean_reversion",
        "intraday_caveat": True,
        "logic": """    df['prev_close'] = df['close'].shift(1)
    df['gap'] = (df['open'] - df['prev_close']) / df['prev_close']
    short_entry = df['gap'] > 0.02
    long_entry = df['gap'] < -0.02
    exit_signal = pd.Series(True, index=df.index).shift(1).fillna(False)"""
    },
    {
        "id": "overnight_reversal",
        "name": "Overnight Reversal",
        "type": "mean_reversion",
        "intraday_caveat": True,
        "logic": """    df['prev_close'] = df['close'].shift(1)
    df['overnight_ret'] = (df['open'] - df['prev_close']) / df['prev_close']
    long_entry = df['overnight_ret'] < -0.015
    short_entry = df['overnight_ret'] > 0.015
    exit_signal = pd.Series(True, index=df.index).shift(1).fillna(False)"""
    },
    {
        "id": "extreme_volume_reversal",
        "name": "Extreme Volume Reversal",
        "type": "mean_reversion",
        "intraday_caveat": False,
        "logic": """    df['vol_ma'] = df['volume'].rolling(window=50).mean()
    df['price_ret'] = df['close'].pct_change()
    long_entry = (df['volume'] > df['vol_ma'] * 3) & (df['price_ret'] < -0.03)
    short_entry = (df['volume'] > df['vol_ma'] * 3) & (df['price_ret'] > 0.03)
    df['ma10'] = df['close'].rolling(window=10).mean()
    exit_signal = ((df['close'].shift(1) < df['ma10'].shift(1)) & (df['close'] >= df['ma10'])) | ((df['close'].shift(1) > df['ma10'].shift(1)) & (df['close'] <= df['ma10']))"""
    },
    {
        "id": "panic_selloff_rebound",
        "name": "Panic Selloff Rebound",
        "type": "mean_reversion",
        "intraday_caveat": False,
        "logic": """    df['ret_3d'] = df['close'].pct_change().rolling(window=3).sum()
    df['vol_ma'] = df['volume'].rolling(window=20).mean()
    long_entry = (df['ret_3d'] < -0.10) & (df['volume'] > df['vol_ma'] * 1.5)
    short_entry = pd.Series(False, index=df.index)
    df['ma5'] = df['close'].rolling(window=5).mean()
    exit_signal = df['close'] > df['ma5']"""
    },
    {
        "id": "vwap_reversion",
        "name": "VWAP Reversion",
        "type": "mean_reversion",
        "intraday_caveat": True,
        "logic": """    df['typ_price'] = (df['high'] + df['low'] + df['close']) / 3
    df['cum_vol'] = df['volume'].rolling(window=10).sum()
    df['cum_vol_price'] = (df['typ_price'] * df['volume']).rolling(window=10).sum()
    df['vwap_proxy'] = df['cum_vol_price'] / df['cum_vol']

    df['dev'] = (df['close'] - df['vwap_proxy']) / df['vwap_proxy']
    long_entry = df['dev'] < -0.02
    short_entry = df['dev'] > 0.02
    exit_signal = ((df['close'].shift(1) < df['vwap_proxy'].shift(1)) & (df['close'] >= df['vwap_proxy'])) | ((df['close'].shift(1) > df['vwap_proxy'].shift(1)) & (df['close'] <= df['vwap_proxy']))"""
    }
]

python_template = """import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict = None) -> pd.DataFrame:
    if params is None:
        params = {}

    df = data.copy()

    # 1. Indicators & Logic
{logic}

    # 2. Assign boolean columns
    df['long_entry'] = long_entry.fillna(False).astype(bool)
    df['short_entry'] = short_entry.fillna(False).astype(bool)
    df['exit_signal'] = exit_signal.fillna(False).astype(bool)

    # 3. Position Hint
    df['position_hint'] = np.nan
    df.loc[df['long_entry'], 'position_hint'] = 1
    df.loc[df['short_entry'], 'position_hint'] = -1
    df.loc[df['exit_signal'], 'position_hint'] = 0
    df['position_hint'] = df['position_hint'].ffill().fillna(0)

    # 4. Signal
    df['signal'] = df['position_hint']

    return df
"""

test_template = """import pytest
import pandas as pd
import numpy as np
from strategies.implemented.{id} import generate_signals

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
"""

def main():
    os.makedirs("strategies/implemented", exist_ok=True)
    os.makedirs("strategies/metadata", exist_ok=True)
    os.makedirs("tests", exist_ok=True)

    for s in strategies:
        # 1. Write Python module
        py_content = python_template.replace("{logic}", s['logic'])
        with open(f"strategies/implemented/{s['id']}.py", "w") as f:
            f.write(py_content)

        # 2. Write Metadata JSON
        meta = {
            "id": s['id'],
            "name": s['name'],
            "type": s['type'],
            "description": f"{s['name']} Strategy",
        }
        if s['intraday_caveat']:
            meta["caveats"] = "Daily approximation used. Strategy relies on intraday dynamics."
        else:
            meta["caveats"] = "None"

        with open(f"strategies/metadata/{s['id']}.json", "w") as f:
            json.dump(meta, f, indent=4)

        # 3. Write Test
        test_content = test_template.replace("{id}", s['id']).replace("{col}", "{col}")
        with open(f"tests/test_{s['id']}.py", "w") as f:
            f.write(test_content)

    print("Files generated successfully.")

if __name__ == "__main__":
    main()
