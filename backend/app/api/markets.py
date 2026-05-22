from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from ..services.market_service import market_service

router = APIRouter(prefix="/markets", tags=["Markets"])

@router.get("", response_model=List[Dict[str, Any]])
def get_markets():
    return market_service.get_all()

@router.get("/{symbol}", response_model=Dict[str, Any])
def get_market(symbol: str):
    market = market_service.get_by_symbol(symbol)
    if not market:
        raise HTTPException(status_code=404, detail="Market not found")
    return market
