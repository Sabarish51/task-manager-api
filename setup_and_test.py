import os
import subprocess
from app.database import Base, engine

# Remove old DB
if os.path.exists("test.db"):
    os.remove("test.db")

# Create tables
Base.metadata.create_all(bind=engine)
print("Database tables created.")

# Run pytest
subprocess.run(["python", "-m", "pytest", "-v"])
