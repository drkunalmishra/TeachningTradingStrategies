import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Generate signals for Bollinger Band Squeeze strategy.
    """
    df = data.copy()

    # Required columns check
    required_cols = ['date', 'close']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Extract params with defaults
    period = params.get('period', 20)
    std_dev = params.get('std_dev', 2.0)
    squeeze_threshold = params.get('squeeze_threshold', 0.05) # Band width %

    # Calculate Bollinger Bands
    df['sma'] = df['close'].rolling(window=period).mean()
    df['std'] = df['close'].rolling(window=period).std()
    df['upper_band'] = df['sma'] + (df['std'] * std_dev)
    df['lower_band'] = df['sma'] - (df['std'] * std_dev)

    # Band width as a percentage of SMA
    df['band_width'] = (df['upper_band'] - df['lower_band']) / df['sma']

    # Squeeze condition
    df['is_squeeze'] = df['band_width'] < squeeze_threshold

    # Breakout logic after squeeze
    # We look for a squeeze in the previous n periods, followed by a breakout of the upper/lower band
    df['was_squeeze'] = df['is_squeeze'].rolling(window=5).max() > 0

    df['position_hint'] = 0

    long_breakout = df['was_squeeze'] & (df['close'] > df['upper_band'])
    short_breakout = df['was_squeeze'] & (df['close'] < df['lower_band'])

    df.loc[long_breakout, 'position_hint'] = 1
    df.loc[short_breakout, 'position_hint'] = -1

    # Carry forward positions until mean reverting to SMA
    long_exit = df['close'] < df['sma']
    short_exit = df['close'] > df['sma']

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

    df = df.drop(columns=['sma', 'std', 'is_squeeze', 'was_squeeze', 'temp_signal', 'temp_state'])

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
