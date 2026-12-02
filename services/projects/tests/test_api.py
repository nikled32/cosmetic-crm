import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import os

from app.main import app
from app.database import get_db, Base

# Берем URL из переменной окружения (в CI мы ее передаем)
# Если переменной нет, используем локальную для тестов (in-memory SQLite - быстро и изолированно)
SQLALCHEMY_DATABASE_URL = "sqlite://"

# Если используем SQLite для тестов (чтобы не зависеть от Postgres локально)
# connect_args={"check_same_thread": False} нужен только для SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Фикстура, которая создает таблицы перед тестами и удаляет после
@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)  # Чистим за собой


# Фикстура для клиента, которая подменяет реальную БД на тестовую
@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()

    # Подменяем зависимость в FastAPI
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    # Возвращаем как было
    app.dependency_overrides.clear()


# ==========================================
# Сами тесты
# ==========================================

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_project(client):
    # Отправляем запрос на создание
    response = client.post(
        "/",  # <-- ИЗМЕНИТЬ: было "/projects", стало "/"
        json={"name": "Test Project", "code": "TEST-001"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Project"
    assert data["code"] == "TEST-001"
    assert "id" in data


def test_list_projects(client):
    # Создаем проект
    client.post("/", json={"name": "Test Project", "code": "TEST-002"}) # <-- ИЗМЕНИТЬ: было "/projects", стало "/"

    # Запрашиваем список
    response = client.get("/") # <-- ИЗМЕНИТЬ: было "/projects", стало "/"
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert data[0]["name"] == "Test Project"

def test_get_missing_project_returns_404(client):
    response = client.get("/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Project not found"


def test_project_detail_includes_products(client):
    created = client.post("/", json={"name": "Cream", "code": "CRM-001"})
    project_id = created.json()["id"]

    product = client.post(
        f"/{project_id}/products",
        json={"name": "Day cream", "category": "cream"},
    )
    assert product.status_code == 201

    response = client.get(f"/{project_id}")
    assert response.status_code == 200
    assert [item["name"] for item in response.json()["products"]] == ["Day cream"]
