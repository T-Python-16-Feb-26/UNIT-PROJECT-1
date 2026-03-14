import json
import os 
from colorama import Fore, Style
from typing import Optional, Dict

USER_FILE = "users.json"

def safe_input(prompt: str) ->str:
    while True:
        try:
            value = input(prompt)
            if value.strip() =="":
                raise ValueError ("input cannot be empty!")
            return value.strip()
        except Exception as e:
            print (Fore.RED + f"Error: {e}" + Style.RESET_ALL)

def load_users() -> Dict:
    try:
        if not os.path.exists(USER_FILE):
            with open(USER_FILE, "w") as f:
                json.dump({"users": []}, f )
        with open (USER_FILE, "r") as f:
            return json.load(f)
    except Exception as e:
        print(Fore.RED + f"File Error: {e}" + Style.RESET_ALL)
        return {"users": []}

def save_user(data: Dict) ->Dict:
    try:
        with open(USER_FILE, "w") as f:
            json.dump(data, f, indent = 4)
    except Exception as e:
        print (Fore.RED + f"Save Error: {e}" + Style.RESET_ALL)

class User:
    def __init__(self, username: str , role :str):
        self.username = username
        self.role = role

    def __repr__ (self)->str: #######
        return f"User(username= {self.username}, role = {self.role})"
    
def register() -> Optional[User]:
    data = load_users()
    username = safe_input("Enter username: ")
    password = safe_input("Enter password: ")
    security_answer = safe_input("Security-Question: What is your favorite color?  ")

    for user in data["users"]:
        if user["username"] == username:
            print (Fore.LIGHTYELLOW_EX+ "Username already exists!" + Style.RESET_ALL)
            return
    new_user = {
        "username": username,
        "password" : password,
        "security_answer": security_answer,
        "role": "user",
        "level": "beginner",
        "points" : 0,
        "mood_history": [],
        "sessions": []
    }

    data["users"].append(new_user)###################################################################
    save_user(data)

    print (Fore.LIGHTGREEN_EX + "Account Created Successfully! "+ Style.RESET_ALL)

def login() -> Optional[User]:
    data = load_users()

    username = safe_input("Username: ")
    password = safe_input("Password: ")

    for user in data["users"]:
        if user["username"] == username and user["password"] == password:
            print (Fore.LIGHTGREEN_EX + "Login Susseccful!" + Style.RESET_ALL)
            return User(username, user["role"])
        
    print(Fore.LIGHTRED_EX + "Invalid credential!" + Style.RESET_ALL)
    return None
