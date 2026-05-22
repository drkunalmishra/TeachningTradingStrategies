import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict = None) -> pd.DataFrame:
    if params is None:
        params = {}

    df = data.copy()

    # 1. Indicators & Logic
    df['typ_price'] = (df['high'] + df['low'] + df['close']) / 3
    df['cum_vol'] = df['volume'].rolling(window=10).sum()
    df['cum_vol_price'] = (df['typ_price'] * df['volume']).rolling(window=10).sum()
    df['vwap_proxy'] = df['cum_vol_price'] / df['cum_vol']

    df['dev'] = (df['close'] - df['vwap_proxy']) / df['vwap_proxy']
    long_entry = df['dev'] < -0.02
    short_entry = df['dev'] > 0.02
    exit_signal = ((df['close'].shift(1) < df['vwap_proxy'].shift(1)) & (df['close'] >= df['vwap_proxy'])) | ((df['close'].shift(1) > df['vwap_proxy'].shift(1)) & (df['close'] <= df['vwap_proxy']))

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
