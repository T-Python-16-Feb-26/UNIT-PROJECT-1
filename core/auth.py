import json

DATA_FILE = "data/students.json"

def login():
    """
    Login function.
    Asks user for email and password, verifies against JSON.
    Returns:
        username (str)
        role (str): "user" or "admin"
    """
    try:
        email = input("Enter your email: ").strip()
        password = input("Enter your password: ").strip()

        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            users = data["users"]

        for username, info in users.items():
            if info["email"] == email:
                if info["password"] == password:
                    role = "admin" if info["role"].lower() == "trainer" else "user"
                    print(f"\nLogin successful! Welcome {username} ({role})\n")
                    return username, role
                else:
                    print("Wrong password!")
                    return None, None

        print("Email not registered!")
        return None, None

    except FileNotFoundError:
        print(f"{DATA_FILE} not found!")
        return None, None
    except Exception as e:
        print(f"Unexpected error during login: {e}")
        return None, None