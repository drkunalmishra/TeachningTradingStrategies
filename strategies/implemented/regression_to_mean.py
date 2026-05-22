import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict = None) -> pd.DataFrame:
    if params is None:
        params = {}

    df = data.copy()

    # 1. Indicators & Logic
    df['ma'] = df['close'].rolling(window=20).mean()
    df['std'] = df['close'].rolling(window=20).std()
    df['upper'] = df['ma'] + 2 * df['std']
    df['lower'] = df['ma'] - 2 * df['std']
    long_entry = df['close'] < df['lower']
    short_entry = df['close'] > df['upper']
    exit_signal = ((df['close'].shift(1) < df['ma'].shift(1)) & (df['close'] >= df['ma'])) | ((df['close'].shift(1) > df['ma'].shift(1)) & (df['close'] <= df['ma']))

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
