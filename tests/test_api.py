import pytest
from httpx import AsyncClient
from app.main import app
from app.database import Base, engine, get_db
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

# --- Setup test database ---
SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test.db"
engine_test = create_engine(SQLALCHEMY_TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine_test)

# Override get_db for tests
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# Create tables
Base.metadata.create_all(bind=engine_test)


@pytest.mark.asyncio
async def test_signup_login_crud():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # --- Signup ---
        response = await ac.post("/auth/signup", json={
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "TestPass123!"
        })
        assert response.status_code == 200
        user = response.json()
        assert user["username"] == "testuser"
        assert "id" in user

        # Duplicate signup
        response_dup = await ac.post("/auth/signup", json={
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "TestPass123!"
        })
        assert response_dup.status_code == 400

        # --- Login ---
        response_login = await ac.post("/auth/login", json={
            "email": "testuser@example.com",
            "password": "TestPass123!"
        })
        assert response_login.status_code == 200
        logged_user = response_login.json()
        assert logged_user["username"] == "testuser"

        # --- Create Task ---
        response_create = await ac.post("/tasks/", json={
            "title": "Task 1",
            "description": "Task description"
        })
        assert response_create.status_code == 200
        task = response_create.json()
        assert task["title"] == "Task 1"
        task_id = task["id"]

        # --- Get Tasks ---
        response_get = await ac.get("/tasks/")
        assert response_get.status_code == 200
        tasks = response_get.json()
        assert len(tasks) > 0

        # --- Update Task ---
        response_update = await ac.put(f"/tasks/{task_id}", json={
            "title": "Task 1 Updated",
            "description": "Updated description",
            "completed": True
        })
        assert response_update.status_code == 200
        updated_task = response_update.json()
        assert updated_task["title"] == "Task 1 Updated"
        assert updated_task["completed"] is True

        # --- Delete Task ---
        response_delete = await ac.delete(f"/tasks/{task_id}")
        assert response_delete.status_code == 200
        deleted_task = response_delete.json()
        assert deleted_task["id"] == task_id

        # --- Get Tasks after delete ---
        response_get_after = await ac.get("/tasks/")
        tasks_after = response_get_after.json()
        assert all(t["id"] != task_id for t in tasks_after)
