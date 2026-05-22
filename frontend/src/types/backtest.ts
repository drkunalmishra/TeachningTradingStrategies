export interface BacktestConfig {
  id: string;
  strategy_id: string;
  market_id: string;
  start_date: string;
  end_date: string;
  initial_capital: number;
  parameters: Record<string, any>;
  transaction_costs: number;
  slippage: number;
}
