import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict = None) -> pd.DataFrame:
    if params is None:
        params = {}

    df = data.copy()

    # 1. Indicators & Logic
    df['prev_close'] = df['close'].shift(1)
    df['overnight_ret'] = (df['open'] - df['prev_close']) / df['prev_close']
    long_entry = df['overnight_ret'] < -0.015
    short_entry = df['overnight_ret'] > 0.015
    exit_signal = (long_entry.shift(1).fillna(False)) | (short_entry.shift(1).fillna(False))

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
