import pytest
from fastapi.testclient import TestClient
from app.db import Base, engine
from app.main import app

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_create_and_run_demo_job():
    created = client.post("/api/jobs", json={
        "title": "Banana Mix-Up",
        "concept": "A turtle helps a panda at a fruit stall."
    })
    assert created.status_code == 201
    job_id = created.json()["id"]
    assert created.json()["status"] == "queued"

    completed = client.post(f"/api/jobs/{job_id}/run")
    assert completed.status_code == 200
    assert completed.json()["status"] == "completed"
    assert "HOOK" in completed.json()["script"]

def test_missing_job_returns_404():
    response = client.get("/api/jobs/99999")
    assert response.status_code == 404
