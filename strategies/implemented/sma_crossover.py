import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Generate signals for Simple Moving Average Crossover strategy.
    """
    df = data.copy()

    # Required columns check
    required_cols = ['date', 'close']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Extract params with defaults
    fast_period = params.get('fast_period', 10)
    slow_period = params.get('slow_period', 30)

    # Calculate indicators
    df['sma_fast'] = df['close'].rolling(window=fast_period).mean()
    df['sma_slow'] = df['close'].rolling(window=slow_period).mean()

    # Determine position hint (1 for long, -1 for short)
    # Long when fast > slow, short when fast < slow
    df['position_hint'] = 0
    df.loc[df['sma_fast'] > df['sma_slow'], 'position_hint'] = 1
    df.loc[df['sma_fast'] < df['sma_slow'], 'position_hint'] = -1

    # Forward fill position hint to handle NaN periods before enough data
    df['position_hint'] = df['position_hint'].ffill().fillna(0).astype(int)

    # Determine signals based on position change
    # Note: Using .shift(1) compares current state to previous state to find crossovers.
    # The actual position entry/exit happens next tick by backtest engine.
    df['signal'] = 0
    df['long_entry'] = False
    df['short_entry'] = False
    df['exit_signal'] = False

    # Calculate signal where position hint changes
    prev_pos = df['position_hint'].shift(1).fillna(0)

    # Long entry: hint changes from <= 0 to 1
    long_cond = (prev_pos <= 0) & (df['position_hint'] == 1)
    df.loc[long_cond, 'long_entry'] = True
    df.loc[long_cond, 'signal'] = 1

    # Short entry: hint changes from >= 0 to -1
    short_cond = (prev_pos >= 0) & (df['position_hint'] == -1)
    df.loc[short_cond, 'short_entry'] = True
    df.loc[short_cond, 'signal'] = -1

    # Flat exit signal
    # SMA always in market in this implementation, so exit is just reversing position
    # But we set exit_signal if we move to 0 hint, though our logic only sets 1/-1.
    exit_cond = (prev_pos != 0) & (df['position_hint'] == 0)
    df.loc[exit_cond, 'exit_signal'] = True

    return df
