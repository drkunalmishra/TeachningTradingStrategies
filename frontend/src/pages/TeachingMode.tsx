import { useState } from "react";

import { BookOpen, CheckCircle, ChevronRight, PlayCircle } from 'lucide-react';
import { cn } from '../components/Layout';

const modules = [
  { id: 1, title: 'Introduction to Quantitative Trading', duration: '15 min' },
  { id: 2, title: 'Understanding Market Data', duration: '20 min' },
  { id: 3, title: 'Basic Trend Following Strategies', duration: '35 min' },
  { id: 4, title: 'Mean Reversion Concepts', duration: '30 min' },
  { id: 5, title: 'Risk Management & Position Sizing', duration: '45 min' },
  { id: 6, title: 'Evaluating Backtest Performance', duration: '40 min' },
];

export function TeachingMode() {
  const [activeModule, setActiveModule] = useState(3);

  return (
    <div className="flex flex-col md:flex-row gap-8 max-w-6xl mx-auto h-[calc(100vh-10rem)]">
      {/* Sidebar */}
      <div className="w-full md:w-80 flex flex-col gap-4 border border-border bg-card rounded-xl overflow-hidden shadow-sm h-full flex-shrink-0">
        <div className="p-4 border-b border-border bg-muted/30">
          <h2 className="font-bold flex items-center gap-2">
            <BookOpen className="w-5 h-5 text-primary" /> Curriculum
          </h2>
          <div className="mt-4 flex items-center gap-2 text-sm text-muted-foreground">
             <div className="flex-1 bg-secondary h-2 rounded-full overflow-hidden">
               <div className="bg-primary h-full w-[40%]"></div>
             </div>
             <span>40%</span>
          </div>
        </div>

        <div className="overflow-y-auto flex-1 p-2 space-y-1">
          {modules.map((mod) => (
            <button
              key={mod.id}
              onClick={() => setActiveModule(mod.id)}
              className={cn(
                "w-full text-left px-3 py-3 rounded-lg text-sm transition-colors flex items-start gap-3",
                activeModule === mod.id
                  ? "bg-primary/10 text-primary font-medium"
                  : "hover:bg-muted text-muted-foreground"
              )}
            >
              {mod.id < 3 ? (
                <CheckCircle className="w-5 h-5 text-green-500 flex-shrink-0 mt-0.5" />
              ) : mod.id === activeModule ? (
                <PlayCircle className="w-5 h-5 text-primary flex-shrink-0 mt-0.5" />
              ) : (
                <div className="w-5 h-5 rounded-full border-2 border-muted-foreground/30 flex-shrink-0 mt-0.5"></div>
              )}
              <div>
                <div className="leading-tight mb-1">{mod.id}. {mod.title}</div>
                <div className="text-xs opacity-70">{mod.duration}</div>
              </div>
            </button>
          ))}
        </div>
      </div>

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col rounded-xl border border-border bg-card shadow-sm overflow-hidden h-full">
        <div className="p-8 flex-1 overflow-y-auto">
          <div className="inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold bg-secondary text-secondary-foreground mb-4">
            Module {activeModule}
          </div>
          <h1 className="text-3xl font-bold mb-6">Basic Trend Following Strategies</h1>

          <div className="prose dark:prose-invert max-w-none space-y-6 text-muted-foreground">
            <p className="text-lg text-foreground">
              Trend following is an investment strategy based on the technical analysis of market prices, rather than on the fundamental strengths of the companies. In financial markets, traders and investors using a trend following strategy believe that prices tend to move upwards or downwards over time.
            </p>

            <h3 className="text-xl font-semibold text-foreground mt-8 mb-4">The Moving Average Crossover</h3>
            <p>
              One of the simplest and most common ways to identify a trend is through moving averages. A moving average constantly updates the average price of an asset over a specific number of periods.
            </p>

            <div className="bg-muted p-6 rounded-lg border border-border my-6">
              <h4 className="font-semibold text-foreground mb-2">Key Concept</h4>
              <p>When a short-term moving average (e.g., 50-day) crosses <strong>above</strong> a long-term moving average (e.g., 200-day), it indicates upward momentum and generates a <strong>buy signal</strong>. This is often called a "Golden Cross".</p>
            </div>

            <p>
              Conversely, when the short-term average crosses below the long-term average, it generates a sell signal (a "Death Cross").
            </p>

            <h3 className="text-xl font-semibold text-foreground mt-8 mb-4">Pros and Cons</h3>
            <ul className="list-disc pl-6 space-y-2">
              <li><strong>Pros:</strong> Can capture massive multi-year trends, reduces emotional decision making, strictly defines risk.</li>
              <li><strong>Cons:</strong> Suffers during sideways or "choppy" markets, low win rate (often 30-40%), requires discipline to endure drawdowns.</li>
            </ul>
          </div>
        </div>

        <div className="p-4 border-t border-border bg-muted/10 flex justify-between items-center">
          <button className="px-4 py-2 text-sm font-medium text-muted-foreground hover:text-foreground disabled:opacity-50">
            Previous
          </button>
          <button className="inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors h-10 px-6 bg-primary text-primary-foreground hover:bg-primary/90">
            Next Module <ChevronRight className="ml-2 w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
}
