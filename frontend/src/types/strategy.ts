export enum StrategyType {
  MOMENTUM = "Momentum",
  MEAN_REVERSION = "Mean Reversion",
  ARBITRAGE = "Arbitrage",
  MARKET_MAKING = "Market Making",
  STATISTICAL = "Statistical",
  OTHER = "Other"
}

export enum ImplementationStatus {
  PROPOSED = "Proposed",
  IN_DEVELOPMENT = "In Development",
  IMPLEMENTED = "Implemented",
  TESTED = "Tested",
  DEPRECATED = "Deprecated"
}

export interface Strategy {
  id: string;
  name: string;
  strategy_type: StrategyType;
  category: string;
  sub_category: string;
  is_directly_backtestable: boolean;
  backtestability_reason?: string;
  used_for: string;
  works_best_in: string;
  main_risk: string;
  backtesting_results_from_papers?: string;
  accuracy_on_nifty?: number;
  accuracy_on_sp?: number;
  signal_to_long: string;
  signal_to_short: string;
  exit_rule: string;
  stop_loss_rule: string;
  take_profit_rule: string;
  horizon: string;
  data_required: string[];
  alternative_data_required: string[];
  backtest_priority: string;
  implementation_complexity: string;
  research_paper_links: string[];
  research_summary: string;
  assumptions: string[];
  backtest_caveats: string;
  market_fit: string;
  required_indicators: string[];
  parameter_defaults: Record<string, any>;
  parameter_ranges: Record<string, any>;
  risk_level: string;
  student_explanation: string;
  formula: string;
  pseudo_code: string;
  implementation_status: ImplementationStatus;
  suitable_for_nifty50: boolean;
  suitable_for_banknifty: boolean;
  suitable_for_sector_indices: boolean;
  suitable_for_sp500: boolean;
  expected_data_frequency: string;
  transaction_cost_sensitivity: string;
  slippage_sensitivity: string;
  overfitting_risk: string;
  survivorship_bias_risk: string;
  lookahead_bias_risk: string;
}
