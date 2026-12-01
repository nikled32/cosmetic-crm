from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_project_lifecycle():
    r = client.post("/projects", json={"name": "Serum A", "code": f"P-{id(object())}"})
    assert r.status_code == 201, r.text
    pid = r.json()["id"]

    detail = client.get(f"/projects/{pid}")
    assert detail.status_code == 200
    assert detail.json()["products"] == []

    prod = client.post(
        f"/projects/{pid}/products",
        json={"name": "Hydra Serum", "category": "serum"},
    )
    assert prod.status_code == 201

    detail = client.get(f"/projects/{pid}").json()
    assert len(detail["products"]) == 1