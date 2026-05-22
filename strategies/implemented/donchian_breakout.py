import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Generate signals for Donchian Channel Breakout strategy.
    """
    df = data.copy()

    # Required columns check
    required_cols = ['date', 'high', 'low', 'close']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Extract params with defaults
    period = params.get('period', 20)

    # Calculate Donchian Channels
    # Shift by 1 to prevent look-ahead bias (the breakout happens when current price exceeds *previous* n-period high)
    df['upper_band'] = df['high'].shift(1).rolling(window=period).max()
    df['lower_band'] = df['low'].shift(1).rolling(window=period).min()
    df['middle_band'] = (df['upper_band'] + df['lower_band']) / 2

    # Breakout logic
    # Buy when close > previous upper band
    # Sell when close < previous lower band
    # Exit when close crosses middle band
    df['position_hint'] = 0

    long_breakout = df['close'] > df['upper_band']
    short_breakout = df['close'] < df['lower_band']

    long_exit = df['close'] < df['middle_band']
    short_exit = df['close'] > df['middle_band']

    conditions = [
        long_breakout,
        short_breakout,
        long_exit,
        short_exit
    ]
    choices = [1, -1, 2, -2]
    df['temp_signal'] = np.select(conditions, choices, default=np.nan)
    df['temp_state'] = df['temp_signal'].ffill()

    df['position_hint'] = 0
    df.loc[df['temp_state'] == 1, 'position_hint'] = 1
    df.loc[df['temp_state'] == -1, 'position_hint'] = -1

    df = df.drop(columns=['temp_signal', 'temp_state'])

    df['signal'] = 0
    df['long_entry'] = False
    df['short_entry'] = False
    df['exit_signal'] = False

    prev_pos = df['position_hint'].shift(1).fillna(0)

    long_cond = (prev_pos <= 0) & (df['position_hint'] == 1)
    df.loc[long_cond, 'long_entry'] = True
    df.loc[long_cond, 'signal'] = 1

    short_cond = (prev_pos >= 0) & (df['position_hint'] == -1)
    df.loc[short_cond, 'short_entry'] = True
    df.loc[short_cond, 'signal'] = -1

    exit_cond = (prev_pos != 0) & (df['position_hint'] == 0)
    df.loc[exit_cond, 'exit_signal'] = True

    return df
