
import { useParams, Link } from 'react-router-dom';
import { mockStrategies } from '../data/mockStrategies';
import { ArrowLeft, Play, Info } from 'lucide-react';
import { EquityCurveChart } from '../components/Charts';

export function StrategyDetail() {
  const { id } = useParams<{ id: string }>();
  const strategy = mockStrategies.find(s => s.id === id);

  if (!strategy) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold mb-4">Strategy not found</h2>
        <Link to="/strategies" className="text-primary hover:underline">Return to Library</Link>
      </div>
    );
  }

  return (
    <div className="flex flex-col gap-8 max-w-5xl mx-auto">
      <div>
        <Link to="/strategies" className="inline-flex items-center text-sm font-medium text-muted-foreground hover:text-foreground mb-4">
          <ArrowLeft className="mr-2 w-4 h-4" /> Back to Library
        </Link>
        <div className="flex flex-col md:flex-row justify-between items-start md:items-end gap-4">
          <div>
            <div className="flex items-center gap-3 mb-2">
              <h1 className="text-3xl font-bold tracking-tight">{strategy.name}</h1>
              <span className="inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold bg-secondary text-secondary-foreground">
                {strategy.category}
              </span>
            </div>
            <p className="text-lg text-muted-foreground max-w-3xl">{strategy.description}</p>
          </div>

          <Link
            to={`/backtest?strategy=${strategy.id}`}
            className="inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring h-10 px-4 py-2 bg-primary text-primary-foreground hover:bg-primary/90"
          >
            <Play className="w-4 h-4 mr-2" /> Run Backtest
          </Link>
        </div>
      </div>

      <div className="grid md:grid-cols-3 gap-6">
        <div className="md:col-span-2 space-y-6">
          <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
            <h3 className="font-semibold text-xl mb-4 flex items-center gap-2">
              <Info className="w-5 h-5 text-primary" /> Logic Overview
            </h3>
            <div className="space-y-4 text-sm leading-relaxed text-muted-foreground">
              <p>
                This strategy is a classic example of {strategy.category.toLowerCase()}. It operates on the principle that
                historical price patterns can provide probabilistic insights into future movements.
              </p>
              <p>
                <strong>Entry Signal:</strong> Triggered when specific conditions aligned with the strategy's core logic are met in the market data.
              </p>
              <p>
                <strong>Exit Signal:</strong> Triggered either by a profit target, a stop-loss mechanism, or a reversal condition indicating the trend has ended.
              </p>
            </div>
          </div>

          <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
             <h3 className="font-semibold text-xl mb-4">Sample Performance</h3>
             <p className="text-sm text-muted-foreground mb-4">Mock data representation of typical performance characteristics.</p>
             <EquityCurveChart />
          </div>
        </div>

        <div className="space-y-6">
          <div className="rounded-xl border border-border bg-card p-6 shadow-sm space-y-4">
             <h3 className="font-semibold text-lg border-b pb-2">Characteristics</h3>
             <div className="flex justify-between items-center text-sm">
               <span className="text-muted-foreground">Complexity</span>
               <span className="font-medium">{strategy.complexity}</span>
             </div>
             <div className="flex justify-between items-center text-sm">
               <span className="text-muted-foreground">Backtestability</span>
               <span className="font-medium">{strategy.backtestability}</span>
             </div>
             <div className="flex justify-between items-center text-sm">
               <span className="text-muted-foreground">Typical Holding Period</span>
               <span className="font-medium">Medium</span>
             </div>
          </div>
        </div>
      </div>
    </div>
  );
}
