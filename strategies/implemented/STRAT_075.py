import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, window: int = 20, **kwargs) -> pd.DataFrame:
    """
    Trendline Break
    """
    df = data.copy()

    # 1. Calculate Indicators
    # Simplistic rolling min/max for trendline approximations
    df['recent_high'] = df['high'].rolling(window=window).max()
    df['recent_low'] = df['low'].rolling(window=window).min()

    # 2. Generate Entry/Exit Signals
    # Breakout above recent high -> Long
    # Breakout below recent low -> Short
    df['long_entry'] = df['close'] > df['recent_high'].shift(1)
    df['short_entry'] = df['close'] < df['recent_low'].shift(1)

    df['exit_long'] = df['close'] < df['recent_low'].shift(1)
    df['exit_short'] = df['close'] > df['recent_high'].shift(1)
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
