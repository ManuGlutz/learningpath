from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError

from app.db import get_db
from app.main import app


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness_check_ok(client):
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_readiness_check_db_unavailable():
    class BrokenSession:
        def execute(self, *args, **kwargs):
            raise SQLAlchemyError("DB nicht erreichbar")

    app.dependency_overrides[get_db] = lambda: BrokenSession()
    try:
        with TestClient(app) as test_client:
            response = test_client.get("/health/ready")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable"}
