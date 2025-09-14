from app.dependencies import Base, engine
from app.models import User, Project, Task

Base.metadata.create_all(bind=engine)
print("Tables created successfully!")
