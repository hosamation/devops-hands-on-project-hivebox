from fastapi.testclient import TestClient

import app as hivebox

client = TestClient(hivebox.app)


def test_version():
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {"version": "0.1.0"}


def test_temperature_average(monkeypatch):
    values = iter([10.0, 20.0, 30.0])
    monkeypatch.setattr(hivebox, "fresh_temperature", lambda box_id: next(values))
    response = client.get("/temperature")
    assert response.status_code == 200
    assert response.json() == {"temperature": 20.0, "unit": "°C", "sensors": 3}


def test_temperature_no_fresh_data(monkeypatch):
    monkeypatch.setattr(hivebox, "fresh_temperature", lambda box_id: None)
    response = client.get("/temperature")
    assert response.status_code == 503
