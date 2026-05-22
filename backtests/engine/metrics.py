import pandas as pd
import numpy as np
from typing import Dict, Any

def calculate_metrics(equity_curve: pd.DataFrame, trades_df: pd.DataFrame, daily_returns: pd.Series) -> Dict[str, Any]:
    metrics = {
        "total_return": 0.0,
        "cagr": 0.0,
        "annualized_volatility": 0.0,
        "sharpe": 0.0,
        "sortino": 0.0,
        "max_drawdown": 0.0,
        "calmar": 0.0,
        "win_rate": 0.0,
        "directional_accuracy": 0.0, # Equivalent to win rate in simple directional setups
        "average_win": 0.0,
        "average_loss": 0.0,
        "profit_factor": 0.0,
        "expectancy": 0.0,
        "number_of_trades": 0,
        "average_holding_period": 0.0,
        "exposure": 0.0,
        "turnover": 0.0,
        "transaction_cost_impact": 0.0,
        "slippage_impact": 0.0
    }

    if equity_curve.empty or trades_df.empty:
        return metrics

    # Performance metrics
    initial_equity = equity_curve['equity'].iloc[0]
    final_equity = equity_curve['equity'].iloc[-1]

    metrics["total_return"] = (final_equity / initial_equity) - 1.0

    days = (equity_curve.index[-1] - equity_curve.index[0]).days
    years = max(days / 365.25, 0.01) # Avoid division by zero

    metrics["cagr"] = (final_equity / initial_equity) ** (1 / years) - 1.0

    trading_days_per_year = 252
    metrics["annualized_volatility"] = daily_returns.std() * np.sqrt(trading_days_per_year)

    if metrics["annualized_volatility"] > 0:
        metrics["sharpe"] = (metrics["cagr"] - 0.0) / metrics["annualized_volatility"]

    negative_returns = daily_returns[daily_returns < 0]
    downside_deviation = negative_returns.std() * np.sqrt(trading_days_per_year)
    if downside_deviation > 0:
        metrics["sortino"] = (metrics["cagr"] - 0.0) / downside_deviation

    rolling_max = equity_curve['equity'].cummax()
    drawdowns = (equity_curve['equity'] - rolling_max) / rolling_max
    metrics["max_drawdown"] = abs(drawdowns.min())

    if metrics["max_drawdown"] > 0:
        metrics["calmar"] = metrics["cagr"] / metrics["max_drawdown"]

    # Trade metrics
    winning_trades = trades_df[trades_df['pnl'] > 0]
    losing_trades = trades_df[trades_df['pnl'] <= 0]

    metrics["number_of_trades"] = len(trades_df)

    if metrics["number_of_trades"] > 0:
        metrics["win_rate"] = len(winning_trades) / metrics["number_of_trades"]
        metrics["directional_accuracy"] = metrics["win_rate"]

    if not winning_trades.empty:
        metrics["average_win"] = winning_trades['pnl'].mean()
    if not losing_trades.empty:
        metrics["average_loss"] = abs(losing_trades['pnl'].mean())

    gross_profits = winning_trades['pnl'].sum()
    gross_losses = abs(losing_trades['pnl'].sum())

    if gross_losses > 0:
        metrics["profit_factor"] = gross_profits / gross_losses
    elif gross_profits > 0:
        metrics["profit_factor"] = float('inf')

    metrics["expectancy"] = (metrics["win_rate"] * metrics["average_win"]) - ((1 - metrics["win_rate"]) * metrics["average_loss"])

    trades_df['duration'] = (trades_df['exit_time'] - trades_df['entry_time']).dt.days
    metrics["average_holding_period"] = trades_df['duration'].mean()

    # Risk/Cost metrics
    time_in_market = (equity_curve['position'] != 0).sum()
    metrics["exposure"] = time_in_market / len(equity_curve)

    total_volume_traded = (trades_df['size'] * trades_df['entry_price']).sum() + (trades_df['size'] * trades_df['exit_price']).sum()
    metrics["turnover"] = total_volume_traded / initial_equity

    metrics["transaction_cost_impact"] = trades_df['entry_cost'].sum() + trades_df['exit_cost'].sum()

    # Estimation for slippage impact (actual impact is baked into pnl, but we approximate total slippage deducted)
    # Assumes config applied slippage per trade
    metrics["slippage_impact"] = metrics["transaction_cost_impact"] # Placeholder, can be refined based on slippage recorded if needed

    return metrics
