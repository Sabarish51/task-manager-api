import secrets

# -----------------------------
# Database settings
# -----------------------------
DB_USER = "postgres"
DB_PASSWORD = "NewStrongPassword123"  # replace with your PostgreSQL password
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "task_manager"

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# -----------------------------
# JWT / Security settings
# -----------------------------
SECRET_KEY = "supersecret1234567890!@#"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
