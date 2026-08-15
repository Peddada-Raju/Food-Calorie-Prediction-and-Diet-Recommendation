"""Integration tests for Flask web routes and API endpoints."""

import io
import pytest
from src.config import SAMPLES_DIR
from web.app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Nutri" in response.data


def test_about_page(client):
    response = client.get("/about")
    assert response.status_code == 200
    assert b"Supported Food Categories" in response.data


def test_predict_page_get(client):
    response = client.get("/predict")
    assert response.status_code == 200
    assert b"Upload Meal Image" in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"


def test_download_results(client):
    payload = {
        "predicted_class": "bread",
        "confidence": 99.5,
        "size": "Medium",
        "nutrition_info": {
            "name": "Bread, white",
            "calories": 265.0,
            "protein": 9.0,
            "total_fat": 3.2,
            "calories_base": 265.0
        },
        "diet_recommendations": ["Enjoy balanced carbohydrates."]
    }
    response = client.post("/download_results", json=payload)
    assert response.status_code == 200
    assert b"FOOD CALORIE PREDICTION" in response.data


def test_predict_api(client):
    sample_images = list(SAMPLES_DIR.glob("*.jpg"))
    if not sample_images:
        pytest.skip("No sample images found.")

    with open(sample_images[0], "rb") as f:
        data = {
            "file": (io.BytesIO(f.read()), "test_food.jpg")
        }
        response = client.post("/predict_api", data=data, content_type="multipart/form-data")
        assert response.status_code == 200
        json_data = response.get_json()
        assert json_data["status"] == "success"
        assert "predicted_class" in json_data["data"]
