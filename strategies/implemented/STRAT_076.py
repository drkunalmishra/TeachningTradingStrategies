import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, period: int = 14, adx_threshold: float = 25.0, **kwargs) -> pd.DataFrame:
    """
    ADX Trend Strength
    """
    df = data.copy()

    # 1. Calculate Indicators
    df['up_move'] = df['high'] - df['high'].shift(1)
    df['down_move'] = df['low'].shift(1) - df['low']

    df['plus_dm'] = np.where((df['up_move'] > df['down_move']) & (df['up_move'] > 0), df['up_move'], 0)
    df['minus_dm'] = np.where((df['down_move'] > df['up_move']) & (df['down_move'] > 0), df['down_move'], 0)

    df['tr0'] = abs(df['high'] - df['low'])
    df['tr1'] = abs(df['high'] - df['close'].shift(1))
    df['tr2'] = abs(df['low'] - df['close'].shift(1))
    df['tr'] = df[['tr0', 'tr1', 'tr2']].max(axis=1)

    df['atr'] = df['tr'].rolling(window=period).mean()

    df['plus_di'] = 100 * (df['plus_dm'].rolling(window=period).mean() / df['atr'])
    df['minus_di'] = 100 * (df['minus_dm'].rolling(window=period).mean() / df['atr'])

    df['dx'] = 100 * abs(df['plus_di'] - df['minus_di']) / (df['plus_di'] + df['minus_di'])
    df['adx'] = df['dx'].rolling(window=period).mean()

    # 2. Generate Entry/Exit Signals
    df['strong_trend'] = df['adx'] > adx_threshold
    df['long_entry'] = df['strong_trend'] & (df['plus_di'] > df['minus_di'])
    df['short_entry'] = df['strong_trend'] & (df['minus_di'] > df['plus_di'])

    df['exit_long'] = df['plus_di'] < df['minus_di']
    df['exit_short'] = df['minus_di'] < df['plus_di']
    df['exit_signal'] = df['exit_long'] | df['exit_short']

    # 3. Position Hint
    # 3. Position Hint
    df['position_hint'] = np.nan
    df.loc[df['long_entry'], 'position_hint'] = 1
    df.loc[df['short_entry'], 'position_hint'] = -1
    df.loc[df['exit_signal'], 'position_hint'] = 0
    df['position_hint'] = df['position_hint'].ffill().fillna(0)
    df['signal'] = df['position_hint'].diff().fillna(0)
    df.drop(columns=['up_move', 'down_move', 'plus_dm', 'minus_dm', 'tr0', 'tr1', 'tr2', 'tr', 'dx', 'exit_long', 'exit_short'], inplace=True, errors='ignore')

    return df
