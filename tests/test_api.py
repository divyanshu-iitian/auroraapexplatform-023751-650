import pytest
from fastapi.testclient import TestClient
from main import app  # Assuming your FastAPI app is instantiated in main.py

client = TestClient(app)

def test_get_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"message": "AuroraApexPlatform is running"}

def test_get_project_status():
    response = client.get("/api/projects/123456")
    assert response.status_code == 200
    assert "project_id" in response.json()
    assert "status" in response.json()

def test_create_new_project():
    project_data = {
        "name": "Test Project",
        "description": "This is a test project for API testing."
    }
    response = client.post("/api/projects", json=project_data)
    assert response.status_code == 201
    assert "project_id" in response.json()

def test_update_project():
    project_id = 123456  # Assuming this project exists
    project_data = {
        "name": "Updated Test Project",
        "description": "This project has been updated for testing purposes."
    }
    response = client.put(f"/api/projects/{project_id}", json=project_data)
    assert response.status_code == 200
    assert "project_id" in response.json()

def test_delete_project():
    project_id = 123456  # Assuming this project exists
    response = client.delete(f"/api/projects/{project_id}")
    assert response.status_code == 204
    # No content returned for delete operation

def test_get_project_recommendations():
    response = client.get("/api/projects/123456/recommendations")
    assert response.status_code == 200
    assert "recommendations" in response.json()

def test_create_code_review():
    review_data = {
        "project_id": 123456,
        "reviewer": "John Doe",
        "comments": "This code needs refactoring."
    }
    response = client.post("/api/code_reviews", json=review_data)
    assert response.status_code == 201
    assert "review_id" in response.json()

def test_get_code_review():
    review_id = 123456  # Assuming this review exists
    response = client.get(f"/api/code_reviews/{review_id}")
    assert response.status_code == 200
    assert "review_id" in response.json()

def test_update_code_review():
    review_id = 123456  # Assuming this review exists
    update_data = {
        "comments": "Updated review comments."
    }
    response = client.put(f"/api/code_reviews/{review_id}", json=update_data)
    assert response.status_code == 200
    assert "review_id" in response.json()

def test_delete_code_review():
    review_id = 123456  # Assuming this review exists
    response = client.delete(f"/api/code_reviews/{review_id}")
    assert response.status_code == 204
    # No content returned for delete operation