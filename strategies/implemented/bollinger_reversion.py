import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Generate signals for Bollinger Band Mean Reversion strategy.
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

    # Calculate Bollinger Bands
    df['sma'] = df['close'].rolling(window=period).mean()
    df['std'] = df['close'].rolling(window=period).std()
    df['upper_band'] = df['sma'] + (df['std'] * std_dev)
    df['lower_band'] = df['sma'] - (df['std'] * std_dev)

    # Position Hint Logic: Mean Reversion
    # Buy when price closes below lower band
    # Sell when price closes above upper band
    # Exit to flat when price crosses middle band (sma)

    df['position_hint'] = 0
    df.loc[df['close'] < df['lower_band'], 'position_hint'] = 1
    df.loc[df['close'] > df['upper_band'], 'position_hint'] = -1

    # We want to exit (hint=0) when crossing SMA.
    # If we are long (hint=1) and close > sma, we exit.
    # If we are short (hint=-1) and close < sma, we exit.
    # We will compute a raw signal and then iterate or vectorized fill.

    # Vectorized state tracking
    long_exit = df['close'] > df['sma']
    short_exit = df['close'] < df['sma']

    # Create a temporary signal column that holds 1 for long entry, -1 for short entry,
    # 2 for long exit, -2 for short exit, and np.nan otherwise.
    conditions = [
        df['close'] < df['lower_band'],
        df['close'] > df['upper_band'],
        long_exit,
        short_exit
    ]
    choices = [1, -1, 2, -2]
    df['temp_signal'] = np.select(conditions, choices, default=np.nan)

    # Forward fill to see the last significant event
    df['temp_state'] = df['temp_signal'].ffill()

    # If last event was long entry (1), and we hit long exit (2), our position becomes 0.
    # If last event was short entry (-1), and we hit short exit (-2), our position becomes 0.
    df['position_hint'] = 0
    df.loc[df['temp_state'] == 1, 'position_hint'] = 1
    df.loc[df['temp_state'] == -1, 'position_hint'] = -1

    # Cleanup temp columns
    df = df.drop(columns=['sma', 'std', 'temp_signal', 'temp_state'])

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
