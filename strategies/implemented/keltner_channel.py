import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Generate signals for Keltner Channel Breakout strategy.
    """
    df = data.copy()

    # Required columns check
    required_cols = ['date', 'high', 'low', 'close']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Extract params with defaults
    period = params.get('period', 20)
    atr_period = params.get('atr_period', 10)
    multiplier = params.get('multiplier', 2.0)

    # Calculate ATR
    prev_close = df['close'].shift(1)
    tr1 = df['high'] - df['low']
    tr2 = (df['high'] - prev_close).abs()
    tr3 = (df['low'] - prev_close).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    df['atr'] = tr.rolling(window=atr_period).mean()

    # Calculate Keltner Channels
    df['ema'] = df['close'].ewm(span=period, adjust=False).mean()
    df['upper_band'] = df['ema'] + (df['atr'] * multiplier)
    df['lower_band'] = df['ema'] - (df['atr'] * multiplier)

    # Breakout logic: buy when breaking above upper band, sell when breaking below lower band
    # Exit when crossing EMA
    df['position_hint'] = 0

    long_breakout = df['close'] > df['upper_band']
    short_breakout = df['close'] < df['lower_band']

    long_exit = df['close'] < df['ema']
    short_exit = df['close'] > df['ema']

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

    df = df.drop(columns=['atr', 'ema', 'temp_signal', 'temp_state'])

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
