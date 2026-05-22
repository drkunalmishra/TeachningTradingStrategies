import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, atr_period: int = 14, breakout_mult: float = 2.0, **kwargs) -> pd.DataFrame:
    """
    ATR Breakout
    """
    df = data.copy()

    # 1. Calculate Indicators
    df['prev_close'] = df['close'].shift(1)
    df['tr0'] = abs(df['high'] - df['low'])
    df['tr1'] = abs(df['high'] - df['prev_close'])
    df['tr2'] = abs(df['low'] - df['prev_close'])
    df['tr'] = df[['tr0', 'tr1', 'tr2']].max(axis=1)
    df['atr'] = df['tr'].rolling(window=atr_period).mean()

    df['rolling_mean'] = df['close'].rolling(window=atr_period).mean()
    df['upper_band'] = df['rolling_mean'] + breakout_mult * df['atr']
    df['lower_band'] = df['rolling_mean'] - breakout_mult * df['atr']

    # 2. Generate Entry/Exit Signals
    df['long_entry'] = df['close'] > df['upper_band'].shift(1)
    df['short_entry'] = df['close'] < df['lower_band'].shift(1)

    df['exit_signal'] = False

    # 3. Compile position hints
    # 3. Position Hint
    df['position_hint'] = np.nan
    df.loc[df['long_entry'], 'position_hint'] = 1
    df.loc[df['short_entry'], 'position_hint'] = -1
    df.loc[df['exit_signal'], 'position_hint'] = 0
    df['position_hint'] = df['position_hint'].ffill().fillna(0)
    df['signal'] = df['position_hint'].diff().fillna(0)
    df.drop(columns=['prev_close', 'tr0', 'tr1', 'tr2', 'tr', 'exit_long', 'exit_short'], inplace=True, errors='ignore')

    return df
