import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_roll_valid_faces_6(client):
    """Result must be an integer between 1 and 6 (inclusive)."""
    res = client.get("/roll?faces=6")
    assert res.status_code == 200
    data = res.get_json()
    assert "result" in data
    assert 1 <= data["result"] <= 6


def test_roll_missing_faces_returns_400(client):
    """Missing faces parameter → 400 bad_request."""
    res = client.get("/roll")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"


def test_roll_faces_1_returns_400(client):
    """faces=1 is invalid (must be >= 2) → 400 bad_request."""
    res = client.get("/roll?faces=1")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"


def test_roll_non_numeric_faces_returns_400(client):
    """Non-integer faces → 400 bad_request."""
    res = client.get("/roll?faces=abc")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"


def test_unknown_route_returns_404_json(client):
    """Unknown route → 404 with JSON error body."""
    res = client.get("/nonexistent")
    assert res.status_code == 404
    data = res.get_json()
    assert data["error"]["type"] == "not_found"
