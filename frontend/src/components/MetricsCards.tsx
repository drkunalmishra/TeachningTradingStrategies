
import { cn } from './Layout';

interface MetricProps {
  label: string;
  value: string | number;
  trend?: 'up' | 'down' | 'neutral';
  trendValue?: string;
  description?: string;
}

export function MetricCard({ label, value, trend, trendValue, description }: MetricProps) {
  return (
    <div className="rounded-xl border border-border bg-card p-6 shadow-sm flex flex-col gap-2">
      <h4 className="text-sm font-medium text-muted-foreground">{label}</h4>
      <div className="flex items-baseline gap-2">
        <span className="text-3xl font-bold tracking-tight">{value}</span>
        {trendValue && (
          <span className={cn(
            "text-xs font-medium px-1.5 py-0.5 rounded-md",
            trend === 'up' ? "text-green-600 bg-green-100 dark:bg-green-900/30 dark:text-green-400" :
            trend === 'down' ? "text-red-600 bg-red-100 dark:bg-red-900/30 dark:text-red-400" :
            "text-gray-600 bg-gray-100 dark:bg-gray-800 dark:text-gray-400"
          )}>
            {trend === 'up' ? '↑' : trend === 'down' ? '↓' : ''} {trendValue}
          </span>
        )}
      </div>
      {description && <p className="text-xs text-muted-foreground mt-1">{description}</p>}
    </div>
  );
}

export function MetricsCards() {
  return (
    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
      <MetricCard
        label="Total Return"
        value="124.5%"
        trend="up"
        trendValue="+12.5% vs Bnk"
        description="Cumulative return over backtest period"
      />
      <MetricCard
        label="Sharpe Ratio"
        value="1.85"
        trend="up"
        trendValue="Excellent"
        description="Risk-adjusted return (Risk-free = 2%)"
      />
      <MetricCard
        label="Max Drawdown"
        value="-14.2%"
        trend="down"
        trendValue="Acceptable"
        description="Largest peak-to-trough drop"
      />
      <MetricCard
        label="Win Rate"
        value="58.3%"
        trend="neutral"
        description="Percentage of profitable trades"
      />
    </div>
  );
}
