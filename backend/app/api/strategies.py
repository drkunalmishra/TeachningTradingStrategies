from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Any, Optional
from ..services.strategy_service import strategy_service

router = APIRouter(prefix="/strategies", tags=["Strategies"])

@router.get("", response_model=List[Dict[str, Any]])
def get_strategies():
    return strategy_service.get_all()

@router.get("/search", response_model=List[Dict[str, Any]])
def search_strategies(q: str = Query(..., description="Search query")):
    return strategy_service.search(q)

@router.get("/filter", response_model=List[Dict[str, Any]])
def filter_strategies(category: Optional[str] = Query(None, description="Category to filter by")):
    return strategy_service.filter(category)

@router.get("/{strategy_id}", response_model=Dict[str, Any])
def get_strategy(strategy_id: str):
    strategy = strategy_service.get_by_id(strategy_id)
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    return strategy
