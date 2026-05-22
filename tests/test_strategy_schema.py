import pytest
from pydantic import ValidationError
from backend.app.models.strategy import Strategy, StrategyType, ImplementationStatus

def test_strategy_valid():
    data = {
        "id": "strategy-001",
        "name": "Moving Average Crossover",
        "strategy_type": "Momentum",
        "category": "Trend Following",
        "sub_category": "Moving Average",
        "is_directly_backtestable": True,
        "backtestability_reason": "Clear rules based on OHLC data",
        "used_for": "Capturing medium-term trends",
        "works_best_in": "Trending markets",
        "main_risk": "Whipsaw in sideways markets",
        "accuracy_on_nifty": 45.5,
        "accuracy_on_sp": 48.2,
        "signal_to_long": "Fast MA crosses above Slow MA",
        "signal_to_short": "Fast MA crosses below Slow MA",
        "exit_rule": "Opposite cross or trailing stop",
        "stop_loss_rule": "ATR-based or previous swing low",
        "take_profit_rule": "Trailing stop or fixed risk-reward ratio",
        "horizon": "Medium-term",
        "data_required": ["OHLCV"],
        "alternative_data_required": [],
        "backtest_priority": "High",
        "implementation_complexity": "Low",
        "research_paper_links": [],
        "research_summary": "Classic trend following approach.",
        "assumptions": ["Trends exist and persist"],
        "backtest_caveats": "Slippage can be significant on entry/exit during volatile crosses",
        "market_fit": "High liquidity equities and indices",
        "required_indicators": ["SMA 50", "SMA 200"],
        "parameter_defaults": {"fast_ma": 50, "slow_ma": 200},
        "parameter_ranges": {"fast_ma": [10, 100], "slow_ma": [100, 300]},
        "risk_level": "Medium",
        "student_explanation": "When a short-term average price goes above a long-term average price, it signals a potential upward trend.",
        "formula": "if SMA(50) > SMA(200) then LONG",
        "pseudo_code": "if fast_ma > slow_ma:\n  buy()\nelse:\n  sell()",
        "implementation_status": "Implemented",
        "suitable_for_nifty50": True,
        "suitable_for_banknifty": True,
        "suitable_for_sector_indices": True,
        "suitable_for_sp500": True,
        "expected_data_frequency": "Daily",
        "transaction_cost_sensitivity": "Medium",
        "slippage_sensitivity": "Medium",
        "overfitting_risk": "Medium",
        "survivorship_bias_risk": "Low",
        "lookahead_bias_risk": "Low"
    }

    strategy = Strategy(**data)
    assert strategy.id == "strategy-001"
    assert strategy.name == "Moving Average Crossover"

def test_strategy_invalid():
    data = {
        "id": "strategy-002",
        # missing required fields
    }
    with pytest.raises(ValidationError):
        Strategy(**data)
