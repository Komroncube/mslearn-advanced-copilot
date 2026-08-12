from main import app, data
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200

def test_cities_spain():
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    assert response.json() == list(data["Spain"].keys())

def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]