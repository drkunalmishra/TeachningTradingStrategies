import pandas as pd
import numpy as np

def generate_signals(data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Generate signals for RSI Oversold / Overbought strategy.
    Long when RSI crosses below oversold, short when RSI crosses above overbought.
    """
    df = data.copy()

    # Required columns check
    required_cols = ['date', 'close']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Extract params with defaults
    rsi_period = params.get('rsi_period', 14)
    oversold = params.get('oversold', 30)
    overbought = params.get('overbought', 70)

    # Calculate RSI
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=rsi_period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=rsi_period).mean()

    rs = gain / loss
    df['rsi'] = 100 - (100 / (1 + rs))

    # Initialize position hint
    # Strategy:
    #   Buy (hint=1) when RSI <= oversold
    #   Sell (hint=-1) when RSI >= overbought
    #   Hold current position in between
    df['position_hint'] = 0
    df.loc[df['rsi'] <= oversold, 'position_hint'] = 1
    df.loc[df['rsi'] >= overbought, 'position_hint'] = -1

    # Carry forward positions until the opposite signal is hit
    # 0s become NaN for ffill, then 0s again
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
