import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, fast_period: int = 1, slow_period: int = 12, **kwargs) -> pd.DataFrame:
    """
    Price Momentum 12-1
    """
    df = data.copy()

    # 1. Calculate Indicators
    # Typically 12-1 momentum is the return over past 12 months excluding the most recent month
    # But since we use OHLCV which might be daily, we'll generalize this to slow/fast periods.

    df['slow_price'] = df['close'].shift(slow_period)
    df['fast_price'] = df['close'].shift(fast_period)
    df['momentum_12_1'] = df['fast_price'] / df['slow_price'] - 1

    # 2. Generate Entry/Exit Signals
    df['long_entry'] = df['momentum_12_1'] > 0
    df['short_entry'] = df['momentum_12_1'] < 0
    df['exit_signal'] = df['long_entry'] | df['short_entry']

    # 3. Position Hint
    df['position_hint'] = 0
    df.loc[df['long_entry'], 'position_hint'] = 1
    df.loc[df['short_entry'], 'position_hint'] = -1

    df['signal'] = df['position_hint'].diff().fillna(0)

    return df
