from fastapi.testclient import TestClient

from app.main import app


def test_unhandled_exception_returns_generic_response_without_internal_details():
    @app.get("/__boom-test-route")
    def boom():
        raise RuntimeError("interner Fehler mit geheimen Details: password=hunter2")

    try:
        with TestClient(app, raise_server_exceptions=False) as test_client:
            response = test_client.get("/__boom-test-route")
    finally:
        app.router.routes = [
            route
            for route in app.router.routes
            if getattr(route, "path", None) != "/__boom-test-route"
        ]

    assert response.status_code == 500
    assert response.json() == {"detail": "Interner Serverfehler"}
    assert "hunter2" not in response.text
    assert "RuntimeError" not in response.text
