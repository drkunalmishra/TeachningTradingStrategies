export interface Strategy {
  id: string;
  name: string;
  description: string;
  category: string;
  complexity: 'Low' | 'Medium' | 'High';
  backtestability: 'High' | 'Medium' | 'Low';
}

export const mockStrategies: Strategy[] = [
  {
    id: '1',
    name: 'Moving Average Crossover',
    description: 'A classic trend-following strategy that triggers a buy signal when a short-term moving average crosses above a long-term moving average.',
    category: 'Trend Following',
    complexity: 'Low',
    backtestability: 'High',
  },
  {
    id: '2',
    name: 'Mean Reversion RSI',
    description: 'A strategy that buys when the Relative Strength Index (RSI) is oversold and sells when it is overbought.',
    category: 'Mean Reversion',
    complexity: 'Medium',
    backtestability: 'High',
  },
  {
    id: '3',
    name: 'Statistical Arbitrage',
    description: 'Pairs trading strategy that exploits temporary pricing inefficiencies between highly correlated assets.',
    category: 'Arbitrage',
    complexity: 'High',
    backtestability: 'Medium',
  },
  {
    id: '4',
    name: 'Breakout Strategy',
    description: 'Enters a position when the price moves outside a defined support or resistance level with increased volume.',
    category: 'Momentum',
    complexity: 'Low',
    backtestability: 'High',
  },
  {
    id: '5',
    name: 'Machine Learning Sentiment',
    description: 'Uses NLP to gauge market sentiment from news and social media to predict short-term price movements.',
    category: 'Alternative Data',
    complexity: 'High',
    backtestability: 'Low',
  }
];
