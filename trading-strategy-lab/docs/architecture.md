# Architecture

## Overview
Trading Strategy Lab is a comprehensive system for developing, backtesting, and analyzing trading strategies.

## Components

### Frontend
- **Framework:** React + Vite + TypeScript
- **Styling:** Tailwind CSS
- **Visualization:** Recharts
- **Testing:** vitest

### Backend
- **Framework:** Python FastAPI
- **Analytics:** pandas, numpy, scipy, statsmodels, scikit-learn
- **Testing:** pytest

### Data Flow
1. Data ingested into `data/raw/`
2. Processed into `data/processed/`
3. Accessed by `strategies/`
4. Backtested using `backtests/engine/`
5. Results stored in `backtests/results/` and visualized via Frontend.
