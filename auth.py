import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USER_FILE = os.path.join(BASE_DIR, "users.txt")

def register_user(username, password):
    with open(USER_FILE, "a", encoding="utf-8") as f:
        f.write(f"{username},{password}\n")

def login_user(username, password):
    if not os.path.exists(USER_FILE):
        return False

    with open(USER_FILE, "r", encoding="utf-8") as f:
        users = f.readlines()

    for user in users:
        u, p = user.strip().split(",")
        if u == username and p == password:
            return True

    return False