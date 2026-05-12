import pytest
from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_get_activities():
    """Test GET /activities returns all activities"""
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data
    assert "description" in data["Chess Club"]
    assert "schedule" in data["Chess Club"]
    assert "max_participants" in data["Chess Club"]
    assert "participants" in data["Chess Club"]


def test_signup_success():
    """Test successful signup for an activity"""
    response = client.post("/activities/Chess Club/signup", params={"email": "test@example.com"})
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "Signed up test@example.com for Chess Club" == data["message"]


def test_signup_already_signed_up():
    """Test signup when student is already signed up"""
    # First signup
    client.post("/activities/Programming Class/signup", params={"email": "duplicate@example.com"})
    # Second signup should fail
    response = client.post("/activities/Programming Class/signup", params={"email": "duplicate@example.com"})
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "Student already signed up for this activity" == data["detail"]


def test_signup_activity_not_found():
    """Test signup for non-existent activity"""
    response = client.post("/activities/Nonexistent Activity/signup", params={"email": "test@example.com"})
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "Activity not found" == data["detail"]


def test_unregister_success():
    """Test successful unregister from an activity"""
    # First signup
    client.post("/activities/Gym Class/signup", params={"email": "unregister@example.com"})
    # Then unregister
    response = client.delete("/activities/Gym Class/unregister", params={"email": "unregister@example.com"})
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "Unregistered unregister@example.com from Gym Class" == data["message"]


def test_unregister_not_registered():
    """Test unregister when student is not registered"""
    response = client.delete("/activities/Soccer Team/unregister?email=notregistered@example.com")
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "Student is not registered for this activity" == data["detail"]


def test_unregister_activity_not_found():
    """Test unregister from non-existent activity"""
    response = client.delete("/activities/Nonexistent Activity/unregister", params={"email": "test@example.com"})
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "Activity not found" == data["detail"]