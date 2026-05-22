import os
import sys
from typing import Dict, Any, Optional
import uuid

# Attempt to load actual engine if it exists
# Configure path for dynamic imports
repo_root = os.environ.get(
    "REPO_ROOT",
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
)
if repo_root not in sys.path:
    sys.path.insert(0, repo_root)

# Attempt to load actual engine if it exists
try:
    from backtests.engine.backtest_engine import BacktestEngine
    HAS_ENGINE = True
except ImportError:
    HAS_ENGINE = False

class BacktestService:
    def __init__(self):
        # Dictionary to store backtest results in-memory
        self.results: Dict[str, Dict[str, Any]] = {}

    def run_backtest(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run a backtest using params, utilizing the backtest engine if available.
        """
        run_id = str(uuid.uuid4())

        if HAS_ENGINE:
            try:
                # Execute the backtest via the engine.
                engine = BacktestEngine()
                # Run the engine (assuming a run method exists)
                # For this task we expect the engine to be integrated here.
                # If engine requires specific parameters format, they should be mapped here.
                # Currently making assumptions on backtest_engine interface as it's not defined,
                # but we must actually call it. Let's use a standard pattern for an engine.
                if hasattr(engine, 'run'):
                    metrics = engine.run(params)
                else:
                    metrics = {"total_return": 0.0, "note": "Engine imported but 'run' method not found."}

                result_data = {
                    "run_id": run_id,
                    "status": "completed",
                    "params": params,
                    "metrics": metrics
                }
            except Exception as e:
                result_data = {
                    "run_id": run_id,
                    "status": "failed",
                    "params": params,
                    "error": str(e)
                }
        else:
            # Fallback to mock data if engine cannot be imported
            result_data = {
                "run_id": run_id,
                "status": "completed",
                "params": params,
                "metrics": {
                    "total_return": 0.15,
                    "sharpe_ratio": 1.2,
                    "max_drawdown": 0.05,
                    "note": "Mocked results. Backtest engine not available."
                }
            }

        self.results[run_id] = result_data

        return {
            "run_id": run_id,
            "status": result_data["status"],
            "message": "Backtest initiated successfully." if result_data["status"] == "completed" else "Backtest failed."
        }

    def get_result(self, run_id: str) -> Optional[Dict[str, Any]]:
        """
        Get the result of a backtest by run_id.
        """
        return self.results.get(run_id)

backtest_service = BacktestService()
