import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Generate signals for Stochastic Oscillator strategy.
    """
    df = data.copy()

    # Required columns check
    required_cols = ['date', 'high', 'low', 'close']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Extract params with defaults
    k_period = params.get('k_period', 14)
    d_period = params.get('d_period', 3)
    oversold = params.get('oversold', 20)
    overbought = params.get('overbought', 80)

    # Calculate Stochastic Oscillator
    lowest_low = df['low'].rolling(window=k_period).min()
    highest_high = df['high'].rolling(window=k_period).max()

    df['stoch_k'] = 100 * ((df['close'] - lowest_low) / (highest_high - lowest_low))
    df['stoch_d'] = df['stoch_k'].rolling(window=d_period).mean()

    # Determine position hint (1 for long, -1 for short)
    # Long when K crosses above D and both are below oversold (simplified to K < oversold and K > D)
    # Short when K crosses below D and both are above overbought (simplified to K > overbought and K < D)

    df['position_hint'] = 0
    long_signal = (df['stoch_k'] < oversold) & (df['stoch_k'] > df['stoch_d'])
    short_signal = (df['stoch_k'] > overbought) & (df['stoch_k'] < df['stoch_d'])

    df.loc[long_signal, 'position_hint'] = 1
    df.loc[short_signal, 'position_hint'] = -1

    # Carry forward positions
    df['position_hint'] = df['position_hint'].replace(0, np.nan).ffill().fillna(0).astype(int)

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
