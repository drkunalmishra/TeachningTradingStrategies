import json
import pandas as pd
from pathlib import Path
from typing import Dict, Tuple, Optional

# Constants
ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
MARKETS_CONFIG_PATH = ROOT_DIR / "data" / "markets" / "markets.json"

def load_market_config(symbol: str) -> Optional[Dict]:
    """
    Load the market configuration for a specific symbol from markets.json.
    """
    if not MARKETS_CONFIG_PATH.exists():
        raise FileNotFoundError(f"Markets config file not found at {MARKETS_CONFIG_PATH}")

    with open(MARKETS_CONFIG_PATH, "r") as f:
        markets = json.load(f)

    for market in markets:
        if market["symbol"] == symbol:
            return market

    return None

def load_csv_data(filepath: str | Path) -> pd.DataFrame:
    """
    Load OHLCV data from a CSV file.
    The expected format is: date,open,high,low,close,volume,symbol,market
    """
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"Data file not found at {filepath}")

    df = pd.read_csv(filepath)

    # Try to parse date right away
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])

    return df

def get_market_data(symbol: str, filepath: str | Path) -> Tuple[Dict, pd.DataFrame]:
    """
    Convenience function to load both market config and its corresponding data.
    """
    config = load_market_config(symbol)
    if config is None:
        raise ValueError(f"Market configuration for {symbol} not found")

    df = load_csv_data(filepath)
    return config, df
