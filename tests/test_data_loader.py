import pytest
from pathlib import Path
from backend.app.data.loader import load_market_config, load_csv_data, get_market_data

def test_load_market_config():
    # Test valid market
    config = load_market_config("NIFTY50")
    assert config is not None
    assert config["symbol"] == "NIFTY50"
    assert config["currency"] == "INR"
    assert "default_backtest_start_date" in config

    # Test invalid market
    config = load_market_config("INVALID")
    assert config is None

def test_load_csv_data():
    sample_path = Path("data/sample/NIFTY50_daily_sample.csv")
    if not sample_path.exists():
        pytest.skip("Sample data not found. Run generator first.")

    df = load_csv_data(sample_path)
    assert not df.empty
    assert list(df.columns) == ["date", "open", "high", "low", "close", "volume", "symbol", "market"]
    assert len(df) > 0
    assert df["symbol"].iloc[0] == "NIFTY50"

def test_get_market_data():
    sample_path = Path("data/sample/BANKNIFTY_daily_sample.csv")
    if not sample_path.exists():
        pytest.skip("Sample data not found. Run generator first.")

    config, df = get_market_data("BANKNIFTY", sample_path)
    assert config["symbol"] == "BANKNIFTY"
    assert not df.empty
    assert df["symbol"].iloc[0] == "BANKNIFTY"
