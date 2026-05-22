import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Generate signals for MACD (Moving Average Convergence Divergence) strategy.
    """
    df = data.copy()

    # Required columns check
    required_cols = ['date', 'close']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Extract params with defaults
    fast_period = params.get('fast_period', 12)
    slow_period = params.get('slow_period', 26)
    signal_period = params.get('signal_period', 9)

    # Calculate indicators
    ema_fast = df['close'].ewm(span=fast_period, adjust=False).mean()
    ema_slow = df['close'].ewm(span=slow_period, adjust=False).mean()
    df['macd_line'] = ema_fast - ema_slow
    df['macd_signal'] = df['macd_line'].ewm(span=signal_period, adjust=False).mean()
    df['macd_hist'] = df['macd_line'] - df['macd_signal']

    # Determine position hint (1 for long, -1 for short)
    df['position_hint'] = 0
    df.loc[df['macd_line'] > df['macd_signal'], 'position_hint'] = 1
    df.loc[df['macd_line'] < df['macd_signal'], 'position_hint'] = -1

    df['position_hint'] = df['position_hint'].ffill().fillna(0).astype(int)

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
