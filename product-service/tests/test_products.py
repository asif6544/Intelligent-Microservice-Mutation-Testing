from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_get_products():
    response = client.get("/products")

    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_get_product():
    response = client.get("/products/1")

    assert response.status_code == 200
    assert response.json()["name"] == "Laptop"


def test_product_not_found():
    response = client.get("/products/999")

    assert response.status_code == 200
    assert response.json()["message"] == "Product not found"
