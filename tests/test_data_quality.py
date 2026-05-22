import pytest
import pandas as pd
import numpy as np
from backend.app.data.quality import check_data_quality

def create_valid_df():
    return pd.DataFrame({
        "date": pd.date_range("2020-01-01", periods=3),
        "open": [100.0, 102.0, 101.0],
        "high": [105.0, 106.0, 103.0],
        "low": [98.0, 100.0, 99.0],
        "close": [101.0, 103.0, 100.0],
        "volume": [1000, 1200, 900],
        "symbol": ["NIFTY50"] * 3,
        "market": ["NSE"] * 3
    })

def test_valid_data():
    df = create_valid_df()
    res = check_data_quality(df, "NIFTY50")
    assert res["status"] == "passed"
    assert len(res["errors"]) == 0

def test_missing_columns():
    df = create_valid_df().drop(columns=["volume"])
    res = check_data_quality(df, "NIFTY50")
    assert res["status"] == "failed"
    assert any("Missing required columns" in e for e in res["errors"])

def test_unsorted_dates():
    df = create_valid_df()
    # Swap row 0 and 1
    df.iloc[0], df.iloc[1] = df.iloc[1].copy(), df.iloc[0].copy()
    res = check_data_quality(df, "NIFTY50")
    assert res["status"] == "failed"
    assert any("not sorted by date" in e for e in res["errors"])

def test_duplicate_dates():
    df = create_valid_df()
    df.loc[1, "date"] = df.loc[0, "date"]
    res = check_data_quality(df, "NIFTY50")
    assert res["status"] == "failed"
    assert any("Duplicate dates" in e for e in res["errors"])

def test_invalid_high_low():
    df = create_valid_df()
    # Make high less than open
    df.loc[0, "high"] = 90.0
    res = check_data_quality(df, "NIFTY50")
    assert res["status"] == "failed"
    assert any("high < open, close, or low" in e for e in res["errors"])

    df = create_valid_df()
    # Make low greater than close
    df.loc[0, "low"] = 110.0
    res = check_data_quality(df, "NIFTY50")
    assert res["status"] == "failed"
    assert any("low > open, close, or high" in e for e in res["errors"])

def test_negative_volume():
    df = create_valid_df()
    df.loc[0, "volume"] = -100
    res = check_data_quality(df, "NIFTY50")
    assert res["status"] == "failed"
    assert any("negative volume" in e for e in res["errors"])

def test_missing_values_warning():
    df = create_valid_df()
    df.loc[0, "close"] = np.nan
    res = check_data_quality(df, "NIFTY50")
    # Missing values give warnings (unless they break other checks, but we mainly warn)
    # Actually wait, our numeric check will fail if it's not numeric, but np.nan is float.
    # We should see a warning.
    assert any("Missing values found" in w for w in res["warnings"])

def test_outlier_warning():
    df = create_valid_df()
    # Create an outlier return
    df.loc[2, "close"] = 150.0 # Huge jump
    res = check_data_quality(df, "NIFTY50")
    assert any("unusually large returns" in w for w in res["warnings"])
