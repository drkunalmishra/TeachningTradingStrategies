import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_get_strategies():
    response = client.get("/strategies")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_search_strategies():
    response = client.get("/strategies/search?q=test")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_filter_strategies():
    response = client.get("/strategies/filter?category=momentum")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_papers():
    response = client.get("/papers")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_markets():
    response = client.get("/markets")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_run_backtest():
    response = client.post("/backtests/run", json={"strategy_id": "test_strat", "symbol": "BTC"})
    assert response.status_code == 200
    data = response.json()
    assert "run_id" in data
    assert "status" in data

def test_get_backtest_result():
    # First run a backtest to get an ID
    run_response = client.post("/backtests/run", json={"strategy_id": "test_strat"})
    run_id = run_response.json()["run_id"]

    # Then fetch result
    response = client.get(f"/backtests/results/{run_id}")
    assert response.status_code == 200
    assert response.json()["run_id"] == run_id
