
import { mockMarkets } from '../data/mockMarkets';
import { TrendingUp, TrendingDown } from 'lucide-react';
import { cn } from '../components/Layout';

export function MarketExplorer() {
  return (
    <div className="flex flex-col gap-8 max-w-5xl mx-auto">
      <div>
        <h1 className="text-3xl font-bold tracking-tight mb-2">Market Explorer</h1>
        <p className="text-muted-foreground">View available market data instruments for backtesting.</p>
      </div>

      <div className="rounded-xl border border-border bg-card overflow-hidden shadow-sm">
        <div className="overflow-x-auto">
          <table className="w-full text-sm text-left">
            <thead className="text-xs text-muted-foreground uppercase bg-muted/50 border-b border-border">
              <tr>
                <th className="px-6 py-4 font-medium">Symbol</th>
                <th className="px-6 py-4 font-medium">Name</th>
                <th className="px-6 py-4 font-medium text-right">Price</th>
                <th className="px-6 py-4 font-medium text-right">Change</th>
                <th className="px-6 py-4 font-medium text-right">% Change</th>
              </tr>
            </thead>
            <tbody>
              {mockMarkets.map((market) => (
                <tr key={market.symbol} className="border-b border-border last:border-0 hover:bg-muted/20 transition-colors">
                  <td className="px-6 py-4 font-semibold">{market.symbol}</td>
                  <td className="px-6 py-4 text-muted-foreground">{market.name}</td>
                  <td className="px-6 py-4 text-right font-medium">${market.price.toFixed(2)}</td>
                  <td className={cn(
                    "px-6 py-4 text-right font-medium",
                    market.change > 0 ? "text-green-500" : market.change < 0 ? "text-red-500" : ""
                  )}>
                    {market.change > 0 ? '+' : ''}{market.change.toFixed(2)}
                  </td>
                  <td className="px-6 py-4 text-right">
                    <span className={cn(
                      "inline-flex items-center gap-1 px-2 py-1 rounded-md text-xs font-medium",
                      market.changePercent > 0 ? "bg-green-500/10 text-green-500" :
                      market.changePercent < 0 ? "bg-red-500/10 text-red-500" : "bg-gray-500/10"
                    )}>
                      {market.changePercent > 0 ? <TrendingUp className="w-3 h-3" /> : <TrendingDown className="w-3 h-3" />}
                      {Math.abs(market.changePercent).toFixed(2)}%
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
