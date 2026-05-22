
import React, { useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { mockStrategies } from '../data/mockStrategies';
import { mockMarkets } from '../data/mockMarkets';
import { Play, Settings2 } from 'lucide-react';

export function BacktestRunner() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const initialStrategy = searchParams.get('strategy') || '';

  const [strategy, setStrategy] = useState(initialStrategy);
  const [symbol, setSymbol] = useState(mockMarkets[0]?.symbol || '');
  const [startDate, setStartDate] = useState('2020-01-01');
  const [endDate, setEndDate] = useState('2023-01-01');
  const [initialCapital, setInitialCapital] = useState('10000');

  const handleRun = (e: React.FormEvent) => {
    e.preventDefault();
    if (strategy && symbol) {
      navigate('/backtest/results');
    }
  };

  return (
    <div className="flex flex-col gap-8 max-w-3xl mx-auto">
      <div>
        <h1 className="text-3xl font-bold tracking-tight mb-2">Backtest Runner</h1>
        <p className="text-muted-foreground">Configure and run simulations for your chosen strategies.</p>
      </div>

      <form onSubmit={handleRun} className="rounded-xl border border-border bg-card shadow-sm p-6 space-y-6">
        <div className="flex items-center gap-2 border-b border-border pb-4 mb-4">
          <Settings2 className="w-5 h-5 text-primary" />
          <h2 className="text-xl font-semibold">Configuration</h2>
        </div>

        <div className="space-y-4">
          <div className="grid sm:grid-cols-2 gap-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Strategy</label>
              <select
                required
                value={strategy}
                onChange={(e) => setStrategy(e.target.value)}
                className="w-full h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
              >
                <option value="" disabled>Select a strategy</option>
                {mockStrategies.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
              </select>
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium">Market Symbol</label>
              <select
                required
                value={symbol}
                onChange={(e) => setSymbol(e.target.value)}
                className="w-full h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
              >
                <option value="" disabled>Select a symbol</option>
                {mockMarkets.map(m => <option key={m.symbol} value={m.symbol}>{m.symbol} - {m.name}</option>)}
              </select>
            </div>
          </div>

          <div className="grid sm:grid-cols-2 gap-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Start Date</label>
              <input
                type="date"
                required
                value={startDate}
                onChange={(e) => setStartDate(e.target.value)}
                className="w-full h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
              />
            </div>
            <div className="space-y-2">
              <label className="text-sm font-medium">End Date</label>
              <input
                type="date"
                required
                value={endDate}
                onChange={(e) => setEndDate(e.target.value)}
                className="w-full h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
              />
            </div>
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium">Initial Capital ($)</label>
            <input
              type="number"
              required
              min="100"
              step="100"
              value={initialCapital}
              onChange={(e) => setInitialCapital(e.target.value)}
              className="w-full h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
            />
          </div>
        </div>

        <div className="pt-4 border-t border-border flex justify-end">
          <button
            type="submit"
            className="inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring h-10 px-6 bg-primary text-primary-foreground hover:bg-primary/90"
          >
            <Play className="w-4 h-4 mr-2" /> Run Simulation
          </button>
        </div>
      </form>
    </div>
  );
}
