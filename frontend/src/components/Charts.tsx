
import { LineChart as RechartsLineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, AreaChart, Area } from 'recharts';

const mockEquityData = Array.from({ length: 50 }).map((_, i) => {
  const date = new Date(2022, 0, i * 7);
  return {
    date: date.toISOString().split('T')[0],
    strategy: 10000 * Math.pow(1.002, i) + (Math.random() * 500 - 250),
    benchmark: 10000 * Math.pow(1.001, i) + (Math.random() * 300 - 150),
  };
});

const mockDrawdownData = mockEquityData.map((d) => {
  return {
    date: d.date,
    drawdown: - (Math.random() * 10),
  }
});


export function EquityCurveChart() {
  return (
    <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
      <h3 className="font-semibold text-lg mb-4">Equity Curve</h3>
      <div className="h-[350px] w-full">
        <ResponsiveContainer width="100%" height="100%">
          <RechartsLineChart data={mockEquityData} margin={{ top: 5, right: 20, bottom: 5, left: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#888" opacity={0.2} />
            <XAxis dataKey="date" stroke="#888" fontSize={12} tickLine={false} axisLine={false} />
            <YAxis stroke="#888" fontSize={12} tickLine={false} axisLine={false} tickFormatter={(value) => `$${value.toLocaleString()}`} />
            <Tooltip
              contentStyle={{ backgroundColor: 'var(--color-card)', borderColor: 'var(--color-border)', borderRadius: '0.5rem' }}
              itemStyle={{ color: 'var(--color-foreground)' }}
            />
            <Legend />
            <Line type="monotone" dataKey="strategy" name="Strategy" stroke="#3b82f6" strokeWidth={2} dot={false} />
            <Line type="monotone" dataKey="benchmark" name="Benchmark (S&P 500)" stroke="#9ca3af" strokeWidth={2} dot={false} strokeDasharray="5 5" />
          </RechartsLineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

export function DrawdownChart() {
  return (
    <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
      <h3 className="font-semibold text-lg mb-4">Drawdown</h3>
      <div className="h-[250px] w-full">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={mockDrawdownData} margin={{ top: 5, right: 20, bottom: 5, left: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#888" opacity={0.2} />
            <XAxis dataKey="date" stroke="#888" fontSize={12} tickLine={false} axisLine={false} />
            <YAxis stroke="#888" fontSize={12} tickLine={false} axisLine={false} tickFormatter={(value) => `${value}%`} />
            <Tooltip
              contentStyle={{ backgroundColor: 'var(--color-card)', borderColor: 'var(--color-border)', borderRadius: '0.5rem' }}
              itemStyle={{ color: 'var(--color-foreground)' }}
            />
            <Area type="monotone" dataKey="drawdown" name="Drawdown %" stroke="#ef4444" fill="#ef4444" fillOpacity={0.2} />
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
