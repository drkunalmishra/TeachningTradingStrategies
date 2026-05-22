from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from ..services.backtest_service import backtest_service

router = APIRouter(prefix="/backtests", tags=["Backtests"])

@router.post("/run", response_model=Dict[str, Any])
def run_backtest(params: Dict[str, Any]):
    return backtest_service.run_backtest(params)

@router.get("/results/{run_id}", response_model=Dict[str, Any])
def get_backtest_result(run_id: str):
    result = backtest_service.get_result(run_id)
    if not result:
        raise HTTPException(status_code=404, detail="Backtest result not found")
    return result
