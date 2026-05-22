export interface Market {
  symbol: string;
  name: string;
  price: number;
  change: number;
  changePercent: number;
}

export const mockMarkets: Market[] = [
  { symbol: 'AAPL', name: 'Apple Inc.', price: 175.50, change: 2.30, changePercent: 1.33 },
  { symbol: 'MSFT', name: 'Microsoft Corp.', price: 330.10, change: -1.20, changePercent: -0.36 },
  { symbol: 'SPY', name: 'SPDR S&P 500 ETF Trust', price: 440.00, change: 5.50, changePercent: 1.27 },
  { symbol: 'QQQ', name: 'Invesco QQQ Trust', price: 370.20, change: 3.80, changePercent: 1.04 },
  { symbol: 'TLT', name: 'iShares 20+ Year Treasury Bond ETF', price: 95.00, change: -0.50, changePercent: -0.52 },
];
