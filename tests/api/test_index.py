def test_index_returns_dashboard(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Dashboard" in response.text
