
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Layout } from './components/Layout';
import { Home } from './pages/Home';
import { StrategyLibrary } from './pages/StrategyLibrary';
import { StrategyDetail } from './pages/StrategyDetail';
import { ResearchPapers } from './pages/ResearchPapers';
import { MarketExplorer } from './pages/MarketExplorer';
import { BacktestRunner } from './pages/BacktestRunner';
import { BacktestResults } from './pages/BacktestResults';
import { StrategyComparison } from './pages/StrategyComparison';
import { TeachingMode } from './pages/TeachingMode';
import { Glossary } from './pages/Glossary';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="strategies" element={<StrategyLibrary />} />
          <Route path="strategies/:id" element={<StrategyDetail />} />
          <Route path="papers" element={<ResearchPapers />} />
          <Route path="markets" element={<MarketExplorer />} />
          <Route path="backtest" element={<BacktestRunner />} />
          <Route path="backtest/results" element={<BacktestResults />} />
          <Route path="compare" element={<StrategyComparison />} />
          <Route path="teaching" element={<TeachingMode />} />
          <Route path="glossary" element={<Glossary />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
