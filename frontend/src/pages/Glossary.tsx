import { useState } from "react";

import { Search } from 'lucide-react';

const glossaryTerms = [
  { term: 'Alpha', definition: 'A measure of performance on a risk-adjusted basis. Alpha takes the volatility of a portfolio and compares its risk-adjusted performance to a benchmark index.' },
  { term: 'Backtesting', definition: 'The process of testing a trading strategy on relevant historical data to ensure its viability before the trader risks any actual capital.' },
  { term: 'Beta', definition: 'A measure of the volatility, or systematic risk, of a security or portfolio in comparison to the market as a whole.' },
  { term: 'Drawdown', definition: 'The peak-to-trough decline during a specific record period of an investment, fund or commodity. A drawdown is usually quoted as the percentage between the peak and the subsequent trough.' },
  { term: 'Mean Reversion', definition: 'A financial theory suggesting that asset prices and historical returns eventually return to their long-run mean or average level.' },
  { term: 'Overfitting', definition: 'A modeling error that occurs when a function is too closely fit to a limited set of data points. In algorithmic trading, an overfitted model will perform well on historical data but poorly in live trading.' },
  { term: 'Sharpe Ratio', definition: 'A measure that indicates the average return minus the risk-free return divided by the standard deviation of return on an investment. It measures risk-adjusted performance.' },
  { term: 'Slippage', definition: 'The difference between the expected price of a trade and the price at which the trade is executed. Slippage often occurs during periods of higher volatility.' },
];

export function Glossary() {
  const [searchTerm, setSearchTerm] = useState('');

  const filteredTerms = glossaryTerms.filter(item =>
    item.term.toLowerCase().includes(searchTerm.toLowerCase()) ||
    item.definition.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="flex flex-col gap-8 max-w-4xl mx-auto">
      <div>
        <h1 className="text-3xl font-bold tracking-tight mb-2">Glossary</h1>
        <p className="text-muted-foreground">Key terms and concepts in quantitative trading.</p>
      </div>

      <div className="relative">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-5 w-5 text-muted-foreground" />
        <input
          type="text"
          placeholder="Search glossary..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full h-12 pl-10 pr-4 rounded-xl border border-input bg-card shadow-sm px-3 py-2 text-base ring-offset-background placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
        />
      </div>

      <div className="space-y-4">
        {filteredTerms.length > 0 ? (
          filteredTerms.map((item) => (
            <div key={item.term} className="rounded-xl border border-border bg-card p-6 shadow-sm hover:border-primary/30 transition-colors">
              <h3 className="text-xl font-bold text-primary mb-2">{item.term}</h3>
              <p className="text-muted-foreground leading-relaxed">{item.definition}</p>
            </div>
          ))
        ) : (
          <div className="text-center py-12 text-muted-foreground">
            No terms found matching "{searchTerm}".
          </div>
        )}
      </div>
    </div>
  );
}
