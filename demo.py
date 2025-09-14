import requests

BASE_URL = "http://127.0.0.1:8000"

# 1️⃣ Register users
users = [
    {"username": "alice", "password": "alice123", "role": "user"},
    {"username": "bob", "password": "bob123", "role": "admin"}
]
tokens = {}
for u in users:
    requests.post(f"{BASE_URL}/register", json=u)
    resp = requests.post(f"{BASE_URL}/login", data={"username": u["username"], "password": u["password"]})
    tokens[u["username"]] = resp.json()["access_token"]

# 2️⃣ Alice creates tasks
alice_headers = {"Authorization": f"Bearer {tokens['alice']}"}
for i in range(1, 4):
    requests.post(f"{BASE_URL}/tasks/", json={"title": f"Task {i}", "description": f"Alice Task {i}"}, headers=alice_headers)

# 3️⃣ Fetch tasks with search/pagination
resp = requests.get(f"{BASE_URL}/tasks/?search=1&skip=0&limit=2", headers=alice_headers)
print("Alice tasks:", resp.json())

# 4️⃣ Admin-only route
bob_headers = {"Authorization": f"Bearer {tokens['bob']}"}
resp = requests.get(f"{BASE_URL}/tasks/all", headers=bob_headers)
print("All tasks (admin):", resp.json())
