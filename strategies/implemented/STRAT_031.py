import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """
    Turtle Trading Rules
    """
    df = data.copy()

    # 1. Calculate Indicators
    df['rolling_max_20'] = df['high'].rolling(window=20).max()
    df['rolling_min_20'] = df['low'].rolling(window=20).min()
    df['rolling_max_10'] = df['high'].rolling(window=10).max()
    df['rolling_min_10'] = df['low'].rolling(window=10).min()

    # 2. Generate Entry/Exit Signals
    # Long entry: Close breaks above 20-day high
    # Short entry: Close breaks below 20-day low
    df['long_entry'] = df['close'] > df['rolling_max_20'].shift(1)
    df['short_entry'] = df['close'] < df['rolling_min_20'].shift(1)

    # Exit signals: Close drops below 10-day low (long) or rises above 10-day high (short)
    df['exit_long'] = df['close'] < df['rolling_min_10'].shift(1)
    df['exit_short'] = df['close'] > df['rolling_max_10'].shift(1)

    df['exit_signal'] = df['exit_long'] | df['exit_short']

    # 3. Position Hint
    # 3. Position Hint
    df['position_hint'] = np.nan
    df.loc[df['long_entry'], 'position_hint'] = 1
    df.loc[df['short_entry'], 'position_hint'] = -1
    df.loc[df['exit_signal'], 'position_hint'] = 0
    df['position_hint'] = df['position_hint'].ffill().fillna(0)
    df['signal'] = df['position_hint'].diff().fillna(0)
    df.drop(columns=['exit_long', 'exit_short'], inplace=True, errors='ignore')

    return df
