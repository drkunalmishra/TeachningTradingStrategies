import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, window: int = 20, **kwargs) -> pd.DataFrame:
    """
    Support and Resistance Breakout
    """
    df = data.copy()

    # 1. Calculate Indicators
    df['support'] = df['low'].rolling(window=window).min()
    df['resistance'] = df['high'].rolling(window=window).max()

    # 2. Generate Entry/Exit Signals
    df['long_entry'] = df['close'] > df['resistance'].shift(1)
    df['short_entry'] = df['close'] < df['support'].shift(1)

    # Simple trailing stop logic for exit
    df['exit_long'] = df['close'] < df['support'].shift(1)
    df['exit_short'] = df['close'] > df['resistance'].shift(1)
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
