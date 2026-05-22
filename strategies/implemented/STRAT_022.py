import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, momentum_period: int = 12, **kwargs) -> pd.DataFrame:
    """
    Time-Series Momentum
    """
    df = data.copy()

    # 1. Calculate Indicators
    # Price change over the period
    df['momentum'] = df['close'] - df['close'].shift(momentum_period)

    # 2. Generate Entry/Exit Signals
    df['long_entry'] = df['momentum'] > 0
    df['short_entry'] = df['momentum'] < 0
    df['exit_signal'] = df['long_entry'] | df['short_entry']

    # 3. Position Hint
    df['position_hint'] = 0
    df.loc[df['long_entry'], 'position_hint'] = 1
    df.loc[df['short_entry'], 'position_hint'] = -1

    df['signal'] = df['position_hint'].diff().fillna(0)

    return df
