from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_signup_login():
    # Signup
    response = client.post("/auth/signup", json={
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "TestPass123!"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"

    # Login
    response = client.post("/auth/login", json={
        "email": "testuser@example.com",
        "password": "TestPass123!"
    })
    assert response.status_code == 200
