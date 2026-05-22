import pandas as pd
import numpy as np

def check_data_quality(df: pd.DataFrame, symbol: str) -> dict:
    """
    Perform data quality checks on the provided OHLCV DataFrame.
    Returns a dictionary with the results of various checks.
    """
    results = {
        "status": "passed",
        "errors": [],
        "warnings": [],
        "symbol": symbol
    }

    if df.empty:
        results["status"] = "failed"
        results["errors"].append("DataFrame is empty")
        return results

    # Required columns exist
    required_cols = ["date", "open", "high", "low", "close", "volume", "symbol", "market"]
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        results["status"] = "failed"
        results["errors"].append(f"Missing required columns: {missing_cols}")
        return results

    # Missing values flagged
    missing_values = df.isnull().sum().to_dict()
    if any(val > 0 for val in missing_values.values()):
        results["warnings"].append(f"Missing values found: {missing_values}")

    # Ensure 'date' is datetime
    try:
        if not pd.api.types.is_datetime64_any_dtype(df["date"]):
             df["date"] = pd.to_datetime(df["date"])
    except Exception as e:
        results["status"] = "failed"
        results["errors"].append(f"Invalid date format: {e}")
        return results

    # Date sorted
    if not df["date"].is_monotonic_increasing:
        results["errors"].append("Data is not sorted by date")
        results["status"] = "failed"

    # No duplicate date rows by symbol
    # First filter by symbol, though usually df passed here is for one symbol
    symbol_df = df[df["symbol"] == symbol]
    if symbol_df["date"].duplicated().any():
        results["errors"].append("Duplicate dates found for symbol")
        results["status"] = "failed"

    # Numeric OHLCV
    numeric_cols = ["open", "high", "low", "close", "volume"]
    for col in numeric_cols:
        if not pd.api.types.is_numeric_dtype(df[col]):
            results["errors"].append(f"Column '{col}' is not numeric")
            results["status"] = "failed"

    if results["status"] == "failed":
        # If types are bad, skip logical numeric checks
        return results

    # high >= open, close, low
    invalid_high = df[(df["high"] < df["open"]) | (df["high"] < df["close"]) | (df["high"] < df["low"])]
    if not invalid_high.empty:
        results["errors"].append(f"Found {len(invalid_high)} rows where high < open, close, or low")
        results["status"] = "failed"

    # low <= open, close, high
    invalid_low = df[(df["low"] > df["open"]) | (df["low"] > df["close"]) | (df["low"] > df["high"])]
    if not invalid_low.empty:
        results["errors"].append(f"Found {len(invalid_low)} rows where low > open, close, or high")
        results["status"] = "failed"

    # volume >= 0
    invalid_vol = df[df["volume"] < 0]
    if not invalid_vol.empty:
        results["errors"].append(f"Found {len(invalid_vol)} rows with negative volume")
        results["status"] = "failed"

    # Outlier returns flagged
    # Calculate daily returns
    returns = df["close"].pct_change()
    # Define an outlier as e.g. > 20% move in a day (could be parameterized)
    outliers = returns[abs(returns) > 0.20]
    if not outliers.empty:
        results["warnings"].append(f"Found {len(outliers)} rows with unusually large returns (>20%)")

    return results
