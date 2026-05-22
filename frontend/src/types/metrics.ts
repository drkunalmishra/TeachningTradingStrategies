export interface Metrics {
  total_return: number;
  annualized_return: number;
  sharpe_ratio: number;
  sortino_ratio?: number;
  max_drawdown: number;
  win_rate: number;
  profit_factor: number;
  total_trades: number;
  calmar_ratio?: number;
  alpha?: number;
  beta?: number;
}
