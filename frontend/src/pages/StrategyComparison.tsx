import { useState } from "react";

import { mockStrategies } from '../data/mockStrategies';
import { LineChart as RechartsLineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const mockCompareData = Array.from({ length: 20 }).map((_, i) => ({
  month: `M${i+1}`,
  strategyA: 100 * Math.pow(1.02, i) + (Math.random() * 5 - 2.5),
  strategyB: 100 * Math.pow(1.015, i) + (Math.random() * 8 - 4),
}));

export function StrategyComparison() {
  const [strategy1, setStrategy1] = useState(mockStrategies[0].id);
  const [strategy2, setStrategy2] = useState(mockStrategies[1].id);

  const s1 = mockStrategies.find(s => s.id === strategy1);
  const s2 = mockStrategies.find(s => s.id === strategy2);

  return (
    <div className="flex flex-col gap-8 max-w-5xl mx-auto">
      <div>
        <h1 className="text-3xl font-bold tracking-tight mb-2">Strategy Comparison</h1>
        <p className="text-muted-foreground">Compare theoretical performance and characteristics side-by-side.</p>
      </div>

      <div className="grid md:grid-cols-2 gap-6 bg-muted/30 p-6 rounded-xl border border-border">
        <div className="space-y-2">
          <label className="text-sm font-medium">Strategy A</label>
          <select
            value={strategy1}
            onChange={(e) => setStrategy1(e.target.value)}
            className="w-full h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
          >
            {mockStrategies.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
          </select>
        </div>
        <div className="space-y-2">
          <label className="text-sm font-medium">Strategy B</label>
          <select
            value={strategy2}
            onChange={(e) => setStrategy2(e.target.value)}
            className="w-full h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
          >
            {mockStrategies.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
          </select>
        </div>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        {/* Strategy A Details */}
        <div className="rounded-xl border border-border bg-card p-6 shadow-sm space-y-4">
          <h2 className="text-xl font-bold text-blue-500">{s1?.name}</h2>
          <span className="inline-block px-2 py-1 bg-secondary text-secondary-foreground text-xs rounded-md">{s1?.category}</span>
          <p className="text-sm text-muted-foreground">{s1?.description}</p>
          <div className="pt-4 border-t border-border grid grid-cols-2 gap-4">
            <div>
              <p className="text-xs text-muted-foreground">Complexity</p>
              <p className="font-medium">{s1?.complexity}</p>
            </div>
            <div>
              <p className="text-xs text-muted-foreground">Backtestability</p>
              <p className="font-medium">{s1?.backtestability}</p>
            </div>
          </div>
        </div>

        {/* Strategy B Details */}
        <div className="rounded-xl border border-border bg-card p-6 shadow-sm space-y-4">
          <h2 className="text-xl font-bold text-green-500">{s2?.name}</h2>
          <span className="inline-block px-2 py-1 bg-secondary text-secondary-foreground text-xs rounded-md">{s2?.category}</span>
          <p className="text-sm text-muted-foreground">{s2?.description}</p>
          <div className="pt-4 border-t border-border grid grid-cols-2 gap-4">
            <div>
              <p className="text-xs text-muted-foreground">Complexity</p>
              <p className="font-medium">{s2?.complexity}</p>
            </div>
            <div>
              <p className="text-xs text-muted-foreground">Backtestability</p>
              <p className="font-medium">{s2?.backtestability}</p>
            </div>
          </div>
        </div>
      </div>

      <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
        <h3 className="font-semibold text-lg mb-4">Relative Performance Comparison (Mock)</h3>
        <div className="h-[350px] w-full">
          <ResponsiveContainer width="100%" height="100%">
            <RechartsLineChart data={mockCompareData} margin={{ top: 5, right: 20, bottom: 5, left: 0 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#888" opacity={0.2} />
              <XAxis dataKey="month" stroke="#888" fontSize={12} tickLine={false} axisLine={false} />
              <YAxis stroke="#888" fontSize={12} tickLine={false} axisLine={false} />
              <Tooltip
                contentStyle={{ backgroundColor: 'var(--color-card)', borderColor: 'var(--color-border)', borderRadius: '0.5rem' }}
                itemStyle={{ color: 'var(--color-foreground)' }}
              />
              <Legend />
              <Line type="monotone" dataKey="strategyA" name={s1?.name || 'Strategy A'} stroke="#3b82f6" strokeWidth={2} dot={false} />
              <Line type="monotone" dataKey="strategyB" name={s2?.name || 'Strategy B'} stroke="#22c55e" strokeWidth={2} dot={false} />
            </RechartsLineChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
