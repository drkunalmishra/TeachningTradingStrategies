import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """
    Heikin-Ashi Trend
    """
    df = data.copy()

    # 1. Calculate Indicators
    df['ha_close'] = (df['open'] + df['high'] + df['low'] + df['close']) / 4

    # Needs iterative calculation for HA open
    ha_open = [df['open'].iloc[0]]
    for i in range(1, len(df)):
        ha_open.append((ha_open[i-1] + df['ha_close'].iloc[i-1]) / 2)
    df['ha_open'] = ha_open

    df['ha_high'] = df[['high', 'ha_open', 'ha_close']].max(axis=1)
    df['ha_low'] = df[['low', 'ha_open', 'ha_close']].min(axis=1)

    df['ha_bull'] = df['ha_close'] > df['ha_open']
    df['ha_bear'] = df['ha_close'] < df['ha_open']

    # 2. Generate Entry/Exit Signals
    # Buy on 2 consecutive bull candles
    df['long_entry'] = df['ha_bull'] & df['ha_bull'].shift(1) & ~df['ha_bull'].shift(2).fillna(False)
    # Sell on 2 consecutive bear candles
    df['short_entry'] = df['ha_bear'] & df['ha_bear'].shift(1) & ~df['ha_bear'].shift(2).fillna(False)

    df['exit_long'] = df['ha_bear']
    df['exit_short'] = df['ha_bull']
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
