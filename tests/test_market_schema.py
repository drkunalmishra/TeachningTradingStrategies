import pytest
from pydantic import ValidationError
from backend.app.models.market import Market

def test_market_valid():
    data = {
        "id": "market-nifty50",
        "name": "Nifty 50",
        "symbol": "^NSEI",
        "exchange": "NSE",
        "country": "India",
        "currency": "INR",
        "market_type": "Equity Index",
        "trading_hours": "09:15 to 15:30 IST"
    }
    market = Market(**data)
    assert market.id == "market-nifty50"
    assert market.name == "Nifty 50"

def test_market_invalid():
    data = {
        "id": "market-sp500"
        # missing required fields
    }
    with pytest.raises(ValidationError):
        Market(**data)
