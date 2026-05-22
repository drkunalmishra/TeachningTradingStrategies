import json
import os
from typing import List, Optional, Dict, Any

class StrategyService:
    def __init__(self):
        # Allow overriding via environment variable
        repo_root = os.environ.get(
            "REPO_ROOT",
            os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        )
        self.catalog_path = os.path.join(repo_root, "strategies", "catalog", "strategy_catalog_180.json")

    def _load_strategies(self) -> List[Dict[str, Any]]:
        if not os.path.exists(self.catalog_path):
            return []
        try:
            with open(self.catalog_path, "r") as f:
                data = json.load(f)
                return data if isinstance(data, list) else data.get("strategies", [])
        except (json.JSONDecodeError, IOError):
            return []

    def get_all(self) -> List[Dict[str, Any]]:
        return self._load_strategies()

    def get_by_id(self, strategy_id: str) -> Optional[Dict[str, Any]]:
        strategies = self._load_strategies()
        for s in strategies:
            if str(s.get("id")) == str(strategy_id):
                return s
        return None

    def search(self, query: str) -> List[Dict[str, Any]]:
        if not query:
            return self.get_all()

        query = query.lower()
        strategies = self._load_strategies()
        result = []
        for s in strategies:
            name = str(s.get("name", "")).lower()
            desc = str(s.get("description", "")).lower()
            if query in name or query in desc:
                result.append(s)
        return result

    def filter(self, category: Optional[str] = None) -> List[Dict[str, Any]]:
        strategies = self._load_strategies()
        if not category:
            return strategies

        category = category.lower()
        result = []
        for s in strategies:
            strat_cat = str(s.get("category", "")).lower()
            if category == strat_cat:
                result.append(s)
        return result

strategy_service = StrategyService()
