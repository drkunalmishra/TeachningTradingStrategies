from typing import List, Optional
from pydantic import BaseModel, Field

class Market(BaseModel):
    id: str = Field(..., description="Unique identifier for the market")
    name: str = Field(..., description="Name of the market (e.g., Nifty 50)")
    symbol: str = Field(..., description="Trading symbol")
    exchange: str = Field(..., description="Exchange (e.g., NSE, NYSE)")
    country: str = Field(..., description="Country of the exchange")
    currency: str = Field(..., description="Trading currency")
    market_type: str = Field(..., description="Type of market (e.g., Equity, Forex, Crypto)")
    trading_hours: str = Field(..., description="Trading hours description")
