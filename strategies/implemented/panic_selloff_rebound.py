import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict = None) -> pd.DataFrame:
    if params is None:
        params = {}

    df = data.copy()

    # 1. Indicators & Logic
    df['ret_3d'] = df['close'].pct_change().rolling(window=3).sum()
    df['vol_ma'] = df['volume'].rolling(window=20).mean()
    long_entry = (df['ret_3d'] < -0.10) & (df['volume'] > df['vol_ma'] * 1.5)
    short_entry = pd.Series(False, index=df.index)
    df['ma5'] = df['close'].rolling(window=5).mean()
    exit_signal = df['close'] > df['ma5']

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
