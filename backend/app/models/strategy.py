from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class StrategyType(str, Enum):
    MOMENTUM = "Momentum"
    MEAN_REVERSION = "Mean Reversion"
    ARBITRAGE = "Arbitrage"
    MARKET_MAKING = "Market Making"
    STATISTICAL = "Statistical"
    OTHER = "Other"

class ImplementationStatus(str, Enum):
    PROPOSED = "Proposed"
    IN_DEVELOPMENT = "In Development"
    IMPLEMENTED = "Implemented"
    TESTED = "Tested"
    DEPRECATED = "Deprecated"

class Strategy(BaseModel):
    id: str = Field(..., description="Unique identifier for the strategy")
    name: str = Field(..., description="Name of the strategy")
    strategy_type: StrategyType
    category: str
    sub_category: str
    is_directly_backtestable: bool
    backtestability_reason: Optional[str] = None
    used_for: str
    works_best_in: str
    main_risk: str
    backtesting_results_from_papers: Optional[str] = None
    accuracy_on_nifty: Optional[float] = None
    accuracy_on_sp: Optional[float] = None
    signal_to_long: str
    signal_to_short: str
    exit_rule: str
    stop_loss_rule: str
    take_profit_rule: str
    horizon: str
    data_required: List[str]
    alternative_data_required: List[str]
    backtest_priority: str
    implementation_complexity: str
    research_paper_links: List[str]
    research_summary: str
    assumptions: List[str]
    backtest_caveats: str
    market_fit: str
    required_indicators: List[str]
    parameter_defaults: Dict[str, Any]
    parameter_ranges: Dict[str, Any]
    risk_level: str
    student_explanation: str
    formula: str
    pseudo_code: str
    implementation_status: ImplementationStatus
    suitable_for_nifty50: bool
    suitable_for_banknifty: bool
    suitable_for_sector_indices: bool
    suitable_for_sp500: bool
    expected_data_frequency: str
    transaction_cost_sensitivity: str
    slippage_sensitivity: str
    overfitting_risk: str
    survivorship_bias_risk: str
    lookahead_bias_risk: str
