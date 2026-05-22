import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, period: int = 10, multiplier: float = 3.0, **kwargs) -> pd.DataFrame:
    """
    Supertrend
    """
    df = data.copy()

    # 1. Calculate Indicators
    df['prev_close'] = df['close'].shift(1)
    df['tr0'] = abs(df['high'] - df['low'])
    df['tr1'] = abs(df['high'] - df['prev_close'])
    df['tr2'] = abs(df['low'] - df['prev_close'])
    df['tr'] = df[['tr0', 'tr1', 'tr2']].max(axis=1)
    df['atr'] = df['tr'].rolling(window=period).mean()

    hl2 = (df['high'] + df['low']) / 2
    df['basic_ub'] = hl2 + (multiplier * df['atr'])
    df['basic_lb'] = hl2 - (multiplier * df['atr'])

    # Simplified vectorized approximation of Supertrend
    df['supertrend'] = np.nan
    df['st_dir'] = 1

    final_ub = [0] * len(df)
    final_lb = [0] * len(df)
    st = [0] * len(df)
    st_dir = [1] * len(df)

    for i in range(1, len(df)):
        if df['basic_ub'].iloc[i] < final_ub[i-1] or df['close'].iloc[i-1] > final_ub[i-1]:
            final_ub[i] = df['basic_ub'].iloc[i]
        else:
            final_ub[i] = final_ub[i-1]

        if df['basic_lb'].iloc[i] > final_lb[i-1] or df['close'].iloc[i-1] < final_lb[i-1]:
            final_lb[i] = df['basic_lb'].iloc[i]
        else:
            final_lb[i] = final_lb[i-1]

        if st_dir[i-1] == 1 and df['close'].iloc[i] < final_lb[i]:
            st_dir[i] = -1
        elif st_dir[i-1] == -1 and df['close'].iloc[i] > final_ub[i]:
            st_dir[i] = 1
        else:
            st_dir[i] = st_dir[i-1]

        st[i] = final_lb[i] if st_dir[i] == 1 else final_ub[i]

    df['supertrend'] = st
    df['st_dir'] = st_dir

    # 2. Generate Entry/Exit Signals
    df['long_entry'] = (df['st_dir'] == 1) & (df['st_dir'].shift(1) == -1)
    df['short_entry'] = (df['st_dir'] == -1) & (df['st_dir'].shift(1) == 1)
    df['exit_signal'] = df['long_entry'] | df['short_entry']

    # 3. Position Hint
    df['position_hint'] = 0
    df.loc[df['long_entry'], 'position_hint'] = 1
    df.loc[df['short_entry'], 'position_hint'] = -1

    df['position_hint'] = df['position_hint'].replace(0, np.nan).ffill().fillna(0)

    df['signal'] = df['position_hint'].diff().fillna(0)

    df.drop(columns=['prev_close', 'tr0', 'tr1', 'tr2', 'tr', 'basic_ub', 'basic_lb'], inplace=True, errors='ignore')

    return df
