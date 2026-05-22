
import { Link } from 'react-router-dom';
import type { Strategy } from '../data/mockStrategies';
import { ArrowRight, Gauge, BrainCircuit } from 'lucide-react';
import { cn } from './Layout';

export function StrategyCard({ strategy }: { strategy: Strategy }) {
  return (
    <div className="flex flex-col rounded-xl border border-border bg-card text-card-foreground shadow-sm overflow-hidden hover:border-primary/50 transition-colors">
      <div className="p-6 flex-1 flex flex-col gap-4">
        <div className="flex justify-between items-start gap-4">
          <h3 className="font-semibold text-lg leading-none tracking-tight">{strategy.name}</h3>
          <span className="inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold bg-secondary text-secondary-foreground">
            {strategy.category}
          </span>
        </div>
        <p className="text-sm text-muted-foreground flex-1">
          {strategy.description}
        </p>

        <div className="flex gap-4 text-xs text-muted-foreground mt-4">
          <div className="flex items-center gap-1.5 tooltip-trigger">
            <Gauge className="w-4 h-4" />
            <span>Complexity: </span>
            <span className={cn(
              "font-medium",
              strategy.complexity === 'Low' ? "text-green-500" : strategy.complexity === 'Medium' ? "text-yellow-500" : "text-red-500"
            )}>{strategy.complexity}</span>
          </div>
          <div className="flex items-center gap-1.5">
            <BrainCircuit className="w-4 h-4" />
            <span>Backtestability: </span>
            <span className={cn(
              "font-medium",
              strategy.backtestability === 'High' ? "text-green-500" : strategy.backtestability === 'Medium' ? "text-yellow-500" : "text-red-500"
            )}>{strategy.backtestability}</span>
          </div>
        </div>
      </div>

      <div className="bg-muted/50 p-4 border-t border-border flex justify-end">
        <Link
          to={`/strategies/${strategy.id}`}
          className="inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors hover:bg-primary hover:text-primary-foreground h-9 px-4 py-2 border border-input bg-background shadow-sm"
        >
          View Details <ArrowRight className="ml-2 w-4 h-4" />
        </Link>
      </div>
    </div>
  );
}
