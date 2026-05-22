import json
import os
from typing import List, Optional, Dict, Any

class MarketService:
    def __init__(self):
        repo_root = os.environ.get(
            "REPO_ROOT",
            os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        )
        self.markets_path = os.path.join(repo_root, "data", "markets", "markets.json")

    def _load_markets(self) -> List[Dict[str, Any]]:
        if not os.path.exists(self.markets_path):
            return []
        try:
            with open(self.markets_path, "r") as f:
                data = json.load(f)
                return data if isinstance(data, list) else data.get("markets", [])
        except (json.JSONDecodeError, IOError):
            return []

    def get_all(self) -> List[Dict[str, Any]]:
        return self._load_markets()

    def get_by_symbol(self, symbol: str) -> Optional[Dict[str, Any]]:
        markets = self._load_markets()
        for m in markets:
            if str(m.get("symbol")).lower() == str(symbol).lower():
                return m
        return None

market_service = MarketService()
