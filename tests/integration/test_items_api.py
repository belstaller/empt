"""Integration tests for the Items REST API.

Uses FastAPI's TestClient to exercise the full stack from HTTP request
through use cases to the in-memory repository.
"""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from src.interfaces.api.dependencies import _get_item_repository
from src.interfaces.api.main import app


@pytest.fixture(autouse=True)
def clear_repository() -> None:
    """Reset the in-memory repository before every test."""
    repo = _get_item_repository()
    repo.clear()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


class TestHealthEndpoint:
    def test_health_returns_200(self, client: TestClient) -> None:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


class TestCreateItem:
    def test_create_item_returns_201(self, client: TestClient) -> None:
        response = client.post(
            "/api/v1/items", json={"name": "Test Item", "description": "desc"}
        )
        assert response.status_code == 201
        body = response.json()
        assert body["name"] == "Test Item"
        assert body["description"] == "desc"
        assert "id" in body
        assert "created_at" in body

    def test_create_duplicate_returns_409(self, client: TestClient) -> None:
        client.post("/api/v1/items", json={"name": "Dup"})
        response = client.post("/api/v1/items", json={"name": "Dup"})
        assert response.status_code == 409

    def test_create_empty_name_returns_422(self, client: TestClient) -> None:
        response = client.post("/api/v1/items", json={"name": ""})
        assert response.status_code == 422


class TestListItems:
    def test_list_returns_empty_initially(self, client: TestClient) -> None:
        response = client.get("/api/v1/items")
        assert response.status_code == 200
        assert response.json() == {"items": [], "total": 0}

    def test_list_returns_created_items(self, client: TestClient) -> None:
        client.post("/api/v1/items", json={"name": "Alpha"})
        client.post("/api/v1/items", json={"name": "Beta"})
        response = client.get("/api/v1/items")
        assert response.json()["total"] == 2


class TestGetItem:
    def test_get_existing_item(self, client: TestClient) -> None:
        created = client.post("/api/v1/items", json={"name": "Gettable"}).json()
        response = client.get(f"/api/v1/items/{created['id']}")
        assert response.status_code == 200
        assert response.json()["id"] == created["id"]

    def test_get_nonexistent_item_returns_404(self, client: TestClient) -> None:
        response = client.get("/api/v1/items/nonexistent-id")
        assert response.status_code == 404


class TestUpdateItem:
    def test_update_name(self, client: TestClient) -> None:
        created = client.post("/api/v1/items", json={"name": "Old"}).json()
        response = client.patch(
            f"/api/v1/items/{created['id']}", json={"name": "New"}
        )
        assert response.status_code == 200
        assert response.json()["name"] == "New"

    def test_update_nonexistent_returns_404(self, client: TestClient) -> None:
        response = client.patch("/api/v1/items/bad-id", json={"name": "X"})
        assert response.status_code == 404


class TestDeleteItem:
    def test_delete_existing_item_returns_204(self, client: TestClient) -> None:
        created = client.post("/api/v1/items", json={"name": "Deletable"}).json()
        response = client.delete(f"/api/v1/items/{created['id']}")
        assert response.status_code == 204

    def test_deleted_item_is_gone(self, client: TestClient) -> None:
        created = client.post("/api/v1/items", json={"name": "Gone"}).json()
        client.delete(f"/api/v1/items/{created['id']}")
        response = client.get(f"/api/v1/items/{created['id']}")
        assert response.status_code == 404

    def test_delete_nonexistent_returns_404(self, client: TestClient) -> None:
        response = client.delete("/api/v1/items/bad-id")
        assert response.status_code == 404
