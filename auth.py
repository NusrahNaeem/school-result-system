# auth.py

users = {
    "admin": {"password": "admin123", "role": "admin"},
    "teacher": {"password": "teacher123", "role": "teacher"},
    "student": {"password": "student123", "role": "student"}
}

def login(username, password):
    user = users.get(username)

    if user and user["password"] == password:
        return user["role"]

    return None