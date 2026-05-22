from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from ..services.paper_service import paper_service

router = APIRouter(prefix="/papers", tags=["Papers"])

@router.get("", response_model=List[Dict[str, Any]])
def get_papers():
    return paper_service.get_all()

@router.get("/by-strategy/{strategy_id}", response_model=List[Dict[str, Any]])
def get_papers_by_strategy(strategy_id: str):
    return paper_service.get_by_strategy(strategy_id)

@router.get("/{paper_id}", response_model=Dict[str, Any])
def get_paper(paper_id: str):
    paper = paper_service.get_by_id(paper_id)
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    return paper
