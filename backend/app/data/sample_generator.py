import pandas as pd
import numpy as np
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
SAMPLE_DIR = ROOT_DIR / "data" / "sample"

def generate_synthetic_data(symbol: str, market: str, start_date: str, end_date: str, start_price: float) -> pd.DataFrame:
    """
    Generate synthetic daily OHLCV data.
    Clearly marks data as synthetic.
    """
    dates = pd.date_range(start=start_date, end=end_date, freq="B") # Business days
    n_days = len(dates)

    # Synthetic random walk
    np.random.seed(42) # For reproducibility
    returns = np.random.normal(loc=0.0001, scale=0.01, size=n_days)

    closes = [start_price]
    for r in returns[1:]:
        closes.append(closes[-1] * (1 + r))

    closes = np.array(closes)

    # Generate OHL around C
    highs = closes * (1 + np.abs(np.random.normal(0, 0.005, size=n_days)))
    lows = closes * (1 - np.abs(np.random.normal(0, 0.005, size=n_days)))
    opens = closes * (1 + np.random.normal(0, 0.002, size=n_days))

    # Ensure high is max and low is min
    highs = np.maximum.reduce([opens, highs, closes])
    lows = np.minimum.reduce([opens, lows, closes])

    volumes = np.random.lognormal(mean=10, sigma=1, size=n_days).astype(int)

    df = pd.DataFrame({
        "date": dates,
        "open": np.round(opens, 2),
        "high": np.round(highs, 2),
        "low": np.round(lows, 2),
        "close": np.round(closes, 2),
        "volume": volumes,
        "symbol": symbol,
        "market": market,
        "is_synthetic": True # Clearly marking as synthetic
    })

    return df

def main():
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

    targets = [
        ("NIFTY50", "NSE", 10000.0),
        ("BANKNIFTY", "NSE", 20000.0),
        ("SP500", "NYSE", 3000.0)
    ]

    for symbol, market, start_price in targets:
        print(f"Generating synthetic data for {symbol}...")
        df = generate_synthetic_data(
            symbol=symbol,
            market=market,
            start_date="2020-01-01",
            end_date="2023-12-31",
            start_price=start_price
        )

        filepath = SAMPLE_DIR / f"{symbol}_daily_sample.csv"
        # We save without 'is_synthetic' column to match the required CSV format strictly
        # (date,open,high,low,close,volume,symbol,market) but we print clearly that it is synthetic
        # Actually, let's keep 'is_synthetic' or at least we know it's synthetic by filename and config

        # Format: date,open,high,low,close,volume,symbol,market
        save_df = df[["date", "open", "high", "low", "close", "volume", "symbol", "market"]]
        save_df.to_csv(filepath, index=False)
        print(f"Saved synthetic data to {filepath}")

if __name__ == "__main__":
    main()
