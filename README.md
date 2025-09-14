# Task Manager API

A simple Task Manager API built with **FastAPI** and **PostgreSQL**.

---

## Steps to Run

```bash
# Step 1. Clone repository
git clone https://github.com/Sabarish51/task-manager-api.git
cd task-manager-api

# Step 2. Create virtual environment and activate
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Linux/Mac

# Step 3. Install dependencies
pip install -r requirements.txt

# Step 4. Setup PostgreSQL database
psql -U postgres -c "CREATE DATABASE task_manager;"

# Step 5. (Optional) Update database config in app/config.py   
# DB_USER = "postgres"
# DB_PASSWORD = "NewStrongPassword123"  
# DB_HOST = "localhost"
# DB_PORT = "5432"
# DB_NAME = "task_manager"

# Step 6. Run the server
uvicorn app.main:app --reload

# Step 7. Open in browser
# Swagger Docs → http://127.0.0.1:8000/docs
# API JSON     → http://127.0.0.1:8000/openapi.json



## Using the API via Swagger UI

After running the server (`uvicorn app.main:app --reload`), open:  
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

after opening server page , 

- Click **POST /auth/signup** → 
  click **Try it out** 
  and give some example to chech the crud operation like copy paste the below content for crosscheck  
-   
{
  "username": "demo_user1",
  "email": "demo1@example.com",
  "password": "StrongPass123"
}
Click Execute → response will show id, username, email.


2. Login

Click POST /auth/login → Try it out

Enter JSON:

{
  "username": "demo_user1",
  "password": "StrongPass123"
}


Click Execute → copy the access_token.

3. Create a Task

Click POST /tasks/ → Try it out

Enter JSON:

{
  "title": "Finish Interview Assignment",
  "description": "Complete Task Manager API"
}


Click Authorize (top-right) → paste:

Bearer <ACCESS_TOKEN>


Click Execute → response shows task id, title, description, completed, owner_id.

4. Get All Tasks

Click GET /tasks/ → Try it out → Execute

Response shows all tasks for the logged-in user.


