# Trading Strategy Lab

A trading strategy research and backtesting application.

## Structure

- `frontend/`: React + Vite + TypeScript + Tailwind CSS + Recharts
- `backend/`: Python FastAPI
- `data/`: Raw, processed, and sample datasets
- `strategies/`: Strategy catalog, implemented strategies, and metadata
- `research/`: Research papers and notes
- `backtests/`: Backtest engine and results
- `reports/`: Generated reports
- `docs/`: Architecture and documentation
- `tests/`: Project-wide tests

## Running the application

### Backend
1. cd `backend/`
2. `pip install -r requirements.txt`
3. `uvicorn app.main:app --reload`

### Frontend
1. cd `frontend/`
2. `npm install`
3. `npm run dev`
