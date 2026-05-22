import json
import os
from typing import List, Optional, Dict, Any

class PaperService:
    def __init__(self):
        repo_root = os.environ.get(
            "REPO_ROOT",
            os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        )
        self.papers_path = os.path.join(repo_root, "research", "papers", "research_papers_seed.json")

    def _load_papers(self) -> List[Dict[str, Any]]:
        if not os.path.exists(self.papers_path):
            return []
        try:
            with open(self.papers_path, "r") as f:
                data = json.load(f)
                return data if isinstance(data, list) else data.get("papers", [])
        except (json.JSONDecodeError, IOError):
            return []

    def get_all(self) -> List[Dict[str, Any]]:
        return self._load_papers()

    def get_by_id(self, paper_id: str) -> Optional[Dict[str, Any]]:
        papers = self._load_papers()
        for p in papers:
            if str(p.get("id")) == str(paper_id):
                return p
        return None

    def get_by_strategy(self, strategy_id: str) -> List[Dict[str, Any]]:
        papers = self._load_papers()
        result = []
        for p in papers:
            strategy_ids = p.get("strategy_ids", [])
            # Also check if it's a single string strategy_id for some reason
            if isinstance(strategy_ids, list):
                if any(str(s_id) == str(strategy_id) for s_id in strategy_ids):
                    result.append(p)
            elif str(p.get("strategy_id")) == str(strategy_id):
                result.append(p)
        return result

paper_service = PaperService()
