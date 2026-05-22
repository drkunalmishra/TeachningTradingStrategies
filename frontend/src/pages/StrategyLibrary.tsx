import { useState } from "react";

import { mockStrategies } from '../data/mockStrategies';
import { StrategyCard } from '../components/StrategyCard';
import { Search, Filter } from 'lucide-react';

export function StrategyLibrary() {
  const [searchTerm, setSearchTerm] = useState('');
  const [categoryFilter, setCategoryFilter] = useState('All');
  const [complexityFilter, setComplexityFilter] = useState('All');
  const [backtestabilityFilter, setBacktestabilityFilter] = useState('All');

  const categories = ['All', ...new Set(mockStrategies.map(s => s.category))];
  const complexities = ['All', 'Low', 'Medium', 'High'];
  const backtestabilities = ['All', 'High', 'Medium', 'Low'];

  const filteredStrategies = mockStrategies.filter(strategy => {
    const matchesSearch = strategy.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
                          strategy.description.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCategory = categoryFilter === 'All' || strategy.category === categoryFilter;
    const matchesComplexity = complexityFilter === 'All' || strategy.complexity === complexityFilter;
    const matchesBacktestability = backtestabilityFilter === 'All' || strategy.backtestability === backtestabilityFilter;

    return matchesSearch && matchesCategory && matchesComplexity && matchesBacktestability;
  });

  return (
    <div className="flex flex-col gap-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight mb-2">Strategy Library</h1>
        <p className="text-muted-foreground">Explore, filter, and discover quantitative trading strategies.</p>
      </div>

      <div className="flex flex-col md:flex-row gap-4 bg-muted/30 p-4 rounded-xl border border-border">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
          <input
            type="text"
            placeholder="Search strategies..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full h-10 pl-9 pr-4 rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50"
          />
        </div>

        <div className="flex flex-col sm:flex-row gap-4">
          <div className="flex items-center gap-2">
            <Filter className="h-4 w-4 text-muted-foreground hidden sm:block" />
            <select
              value={categoryFilter}
              onChange={(e) => setCategoryFilter(e.target.value)}
              className="h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
            >
              <option value="All" disabled className="text-muted-foreground">Category</option>
              {categories.map(c => <option key={c} value={c}>{c === 'All' ? 'All Categories' : c}</option>)}
            </select>
          </div>

          <select
            value={complexityFilter}
            onChange={(e) => setComplexityFilter(e.target.value)}
            className="h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
          >
            <option value="All" disabled className="text-muted-foreground">Complexity</option>
            {complexities.map(c => <option key={c} value={c}>{c === 'All' ? 'All Complexities' : c}</option>)}
          </select>

          <select
            value={backtestabilityFilter}
            onChange={(e) => setBacktestabilityFilter(e.target.value)}
            className="h-10 rounded-md border border-input bg-background px-3 py-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
          >
            <option value="All" disabled className="text-muted-foreground">Backtestability</option>
            {backtestabilities.map(c => <option key={c} value={c}>{c === 'All' ? 'All Backtestability' : c}</option>)}
          </select>
        </div>
      </div>

      {filteredStrategies.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredStrategies.map((strategy) => (
            <StrategyCard key={strategy.id} strategy={strategy} />
          ))}
        </div>
      ) : (
        <div className="text-center py-12 border border-dashed rounded-xl bg-muted/10">
          <p className="text-muted-foreground">No strategies found matching your filters.</p>
          <button
            onClick={() => {
              setSearchTerm('');
              setCategoryFilter('All');
              setComplexityFilter('All');
              setBacktestabilityFilter('All');
            }}
            className="mt-4 text-primary hover:underline text-sm font-medium"
          >
            Clear filters
          </button>
        </div>
      )}
    </div>
  );
}
