import pandas as pd
from typing import Tuple, Dict, Any
from backtests.engine.config import BacktestConfig, TradingMode, PositionSizing
from backtests.engine.portfolio import Portfolio
from backtests.engine.trades import TradeDirection
from backtests.engine.metrics import calculate_metrics
from backtests.engine.reporting import generate_caveats

def run_backtest(ohlcv: pd.DataFrame, signals: pd.DataFrame, config: BacktestConfig) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, Dict[str, Any], list]:
    """
    Run backtest using an iterative event-driven simulation.
    Accepts OHLCV and signals DataFrame (expected to have a 'signal' column where 1 = long, -1 = short, 0 = flat).
    """
    # Ensure aligned data and timezone consistency if any
    data = ohlcv.copy()
    data['signal'] = signals['signal'].fillna(0)

    # Shift signals to avoid look-ahead bias and apply signal delay
    data['target_position'] = data['signal'].shift(config.signal_delay).fillna(0)

    portfolio = Portfolio(config.initial_capital)

    # Track holding period
    bars_held = 0
    blocked_direction = 0

    for timestamp, row in data.iterrows():
        current_price = row['close']
        high_price = row['high']
        low_price = row['low']

        target_dir = int(row['target_position'])

        # Enforce trading modes
        if config.mode == TradingMode.LONG_ONLY and target_dir == TradeDirection.SHORT:
            target_dir = 0
        if config.mode == TradingMode.SHORT_ONLY and target_dir == TradeDirection.LONG:
            target_dir = 0

        current_dir = portfolio.current_direction
        started_bar_with_position = (current_dir != 0)
        direction_closed = 0

        # 1. Process Exit conditions (SL, TP, Max Holding, Signal reversal)
        exit_reason = None
        exit_price = current_price

        if portfolio.open_trade:
            bars_held += 1
            entry_price = portfolio.open_trade.entry_price

            # Check Max Holding Period
            if config.max_holding_period is not None and bars_held >= config.max_holding_period:
                exit_reason = "max_holding_period"

            # Check Stop Loss / Take Profit
            if current_dir == TradeDirection.LONG:
                if config.stop_loss is not None and low_price <= entry_price * (1 - config.stop_loss):
                    exit_reason = "stop_loss"
                    exit_price = entry_price * (1 - config.stop_loss)
                elif config.take_profit is not None and high_price >= entry_price * (1 + config.take_profit):
                    exit_reason = "take_profit"
                    exit_price = entry_price * (1 + config.take_profit)
            elif current_dir == TradeDirection.SHORT:
                if config.stop_loss is not None and high_price >= entry_price * (1 + config.stop_loss):
                    exit_reason = "stop_loss"
                    exit_price = entry_price * (1 + config.stop_loss)
                elif config.take_profit is not None and low_price <= entry_price * (1 - config.take_profit):
                    exit_reason = "take_profit"
                    exit_price = entry_price * (1 - config.take_profit)

            # Check signal change
            if exit_reason is None and target_dir != current_dir:
                exit_reason = "signal"
                exit_price = current_price

            # Execute Exit
            if exit_reason:
                trade_value = portfolio.current_position_size * exit_price
                cost = (trade_value * config.transaction_cost) + (trade_value * config.slippage)
                direction_closed = portfolio.current_direction
                if exit_reason in ["stop_loss", "take_profit", "max_holding_period"]:
                    blocked_direction = direction_closed

                portfolio.close_position(timestamp, exit_price, cost, reason=exit_reason)
                current_dir = 0
                bars_held = 0

        # Reset blocked direction if target direction changes
        if target_dir != blocked_direction:
            blocked_direction = 0

        # 2. Process Entry conditions
        should_enter = False
        if current_dir == 0 and target_dir != 0 and target_dir != blocked_direction:
            if not started_bar_with_position:
                should_enter = True
            elif direction_closed != target_dir:
                should_enter = True

        if should_enter:
            # Determine position size
            entry_price = current_price

            if config.position_sizing == PositionSizing.ALL_IN:
                capital_to_risk = portfolio.capital
            elif config.position_sizing == PositionSizing.FIXED_FRACTION:
                capital_to_risk = portfolio.capital * config.position_size_value
            elif config.position_sizing == PositionSizing.FIXED_AMOUNT:
                capital_to_risk = config.position_size_value
            else:
                capital_to_risk = portfolio.capital

            size = capital_to_risk / entry_price

            # Apply slippage to entry price
            if target_dir == TradeDirection.LONG:
                actual_entry_price = entry_price * (1 + config.slippage)
            else:
                actual_entry_price = entry_price * (1 - config.slippage)

            trade_value = size * actual_entry_price
            cost = trade_value * config.transaction_cost

            portfolio.open_position(timestamp, actual_entry_price, size, target_dir, cost)
            bars_held = 0

        # Update daily equity
        portfolio.update_equity(timestamp, current_price)

    # Close any open position at the end of the backtest
    if portfolio.open_trade:
        last_ts = data.index[-1]
        last_price = data['close'].iloc[-1]
        trade_value = portfolio.current_position_size * last_price
        cost = (trade_value * config.transaction_cost) + (trade_value * config.slippage)
        portfolio.close_position(last_ts, last_price, cost, reason="end_of_backtest")
        # Ensure equity is updated for the last close
        portfolio.equity_curve_records[-1]['equity'] = portfolio.capital
        portfolio.equity_curve_records[-1]['position'] = 0

    # Generate outputs
    equity_curve = portfolio.get_equity_curve()
    trades_df = portfolio.get_trades_df()

    if not equity_curve.empty:
        daily_returns = equity_curve['equity'].pct_change().fillna(0)
    else:
        daily_returns = pd.Series(dtype=float)

    metrics = calculate_metrics(equity_curve, trades_df, daily_returns)
    caveats = generate_caveats(config)

    return trades_df, equity_curve, daily_returns, metrics, caveats
