import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, step: float = 0.02, max_step: float = 0.2, **kwargs) -> pd.DataFrame:
    """
    Parabolic SAR
    """
    df = data.copy()

    # Very simplified PSAR approximation for vectorization, since true PSAR is inherently iterative
    # We will use a fast EMA vs slow EMA cross as a proxy if we must vectorize, but let's try a simple iterative approach

    psar = df['close'].copy()
    bull = True
    af = step
    ep = df['high'].iloc[0]
    psar.iloc[0] = df['low'].iloc[0]

    psar_list = [psar.iloc[0]]
    bull_list = [bull]

    for i in range(1, len(df)):
        prev_psar = psar_list[i-1]
        if bull:
            current_psar = prev_psar + af * (ep - prev_psar)
            if df['low'].iloc[i] < current_psar:
                bull = False
                current_psar = ep
                ep = df['low'].iloc[i]
                af = step
            else:
                if df['high'].iloc[i] > ep:
                    ep = df['high'].iloc[i]
                    af = min(af + step, max_step)
        else:
            current_psar = prev_psar - af * (prev_psar - ep)
            if df['high'].iloc[i] > current_psar:
                bull = True
                current_psar = ep
                ep = df['high'].iloc[i]
                af = step
            else:
                if df['low'].iloc[i] < ep:
                    ep = df['low'].iloc[i]
                    af = min(af + step, max_step)

        psar_list.append(current_psar)
        bull_list.append(bull)

    df['psar'] = psar_list
    df['bull'] = bull_list

    # 2. Generate Entry/Exit Signals
    df['long_entry'] = df['bull'] & ~df['bull'].shift(1).fillna(False)
    df['short_entry'] = ~df['bull'] & df['bull'].shift(1).fillna(True)

    df['exit_signal'] = df['long_entry'] | df['short_entry']

    # 3. Position Hint
    df['position_hint'] = 0
    df.loc[df['long_entry'], 'position_hint'] = 1
    df.loc[df['short_entry'], 'position_hint'] = -1

    df['position_hint'] = df['position_hint'].replace(0, np.nan).ffill().fillna(0)

    df['signal'] = df['position_hint'].diff().fillna(0)

    return df
