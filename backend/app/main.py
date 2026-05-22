from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Trading Strategy Lab API")

# Configure CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins in development
    allow_credentials=False,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

from .api import strategies, papers, markets, backtests

app.include_router(strategies.router)
app.include_router(papers.router)
app.include_router(markets.router)
app.include_router(backtests.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
