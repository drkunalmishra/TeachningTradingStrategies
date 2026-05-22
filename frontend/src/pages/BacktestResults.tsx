
import { Link } from 'react-router-dom';
import { ArrowLeft, Save, Share2 } from 'lucide-react';
import { MetricsCards } from '../components/MetricsCards';
import { EquityCurveChart, DrawdownChart } from '../components/Charts';

export function BacktestResults() {
  return (
    <div className="flex flex-col gap-8 max-w-6xl mx-auto">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-end gap-4">
        <div>
          <Link to="/backtest" className="inline-flex items-center text-sm font-medium text-muted-foreground hover:text-foreground mb-4">
            <ArrowLeft className="mr-2 w-4 h-4" /> New Backtest
          </Link>
          <h1 className="text-3xl font-bold tracking-tight mb-2">Backtest Results</h1>
          <p className="text-muted-foreground">Moving Average Crossover on AAPL (2020-01-01 to 2023-01-01)</p>
        </div>
        <div className="flex gap-2">
          <button className="inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors border border-input bg-background h-9 px-4 hover:bg-accent hover:text-accent-foreground">
            <Save className="w-4 h-4 mr-2" /> Save
          </button>
          <button className="inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors border border-input bg-background h-9 px-4 hover:bg-accent hover:text-accent-foreground">
            <Share2 className="w-4 h-4 mr-2" /> Share
          </button>
        </div>
      </div>

      <MetricsCards />

      <div className="grid lg:grid-cols-2 gap-6">
        <EquityCurveChart />
        <DrawdownChart />
      </div>
    </div>
  );
}
