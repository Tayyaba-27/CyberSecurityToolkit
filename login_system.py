import json
import hashlib
import os
import time
from activity_logger import write_log
from colorama import Fore

from utils import *

DATABASE = "data/users.json"


# -------------------------------
# Load Database
# -------------------------------

def load_users():

    if not os.path.exists(DATABASE):

        return {}

    with open(DATABASE, "r") as file:

        return json.load(file)


# -------------------------------
# Save Database
# -------------------------------

def save_users(users):

    with open(DATABASE, "w") as file:

        json.dump(users, file, indent=4)


# -------------------------------
# Hash Password
# -------------------------------

def hash_password(password):

    return hashlib.sha256(password.encode()).hexdigest()


# -------------------------------
# Register User
# -------------------------------

def register():

    heading("REGISTER USER")

    users = load_users()

    username = input("Username : ")

    if username in users:

        error("User Already Exists")

        pause()

        return

    password = input("Password : ")

    users[username] = {

        "password": hash_password(password),

        "attempts": 0,

        "locked": False,

        "last_login": "Never"

    }

    save_users(users)

    success("Registration Successful")

    pause()


# -------------------------------
# Login
# -------------------------------

def login():

    heading("LOGIN")

    users = load_users()

    username = input("Username : ")

    password = input("Password : ")

    if username not in users:

        error("User Not Found")

        pause()

        return

    if users[username]["locked"]:

        error("Account Locked")

        pause()

        return

    hashed = hash_password(password)

    if hashed == users[username]["password"]:

        users[username]["attempts"] = 0

        users[username]["last_login"] = time.ctime()

        save_users(users)

        success("Login Successful")

        write_log(
             "Login System",
            "User Login",
            "Success"
            )

        print()

        print(Fore.GREEN + "Welcome", username)

        print("Last Login :", users[username]["last_login"])

    else:

        users[username]["attempts"] += 1

        if users[username]["attempts"] >= 3:

            users[username]["locked"] = True

            error("Account Locked (3 Failed Attempts)")

            write_log(
            "Login System",
            "User Login",
            "Failed"
                    )

        else:

            remaining = 3 - users[username]["attempts"]

            error(f"Wrong Password ({remaining} Attempts Left)")

        save_users(users)

    pause()


# -------------------------------
# Change Password
# -------------------------------

def change_password():

    heading("CHANGE PASSWORD")

    users = load_users()

    username = input("Username : ")

    old = input("Current Password : ")

    if username not in users:

        error("User Not Found")

        pause()

        return

    if hash_password(old) != users[username]["password"]:

        error("Incorrect Password")

        pause()

        return

    new = input("New Password : ")

    users[username]["password"] = hash_password(new)

    save_users(users)

    success("Password Updated")

    pause()


# -------------------------------
# Unlock User
# -------------------------------

def unlock_user():

    heading("UNLOCK USER")

    users = load_users()

    username = input("Username : ")

    if username not in users:

        error("User Not Found")

        pause()

        return

    users[username]["locked"] = False

    users[username]["attempts"] = 0

    save_users(users)

    success("Account Unlocked")

    pause()


# -------------------------------
# Menu
# -------------------------------

def login_menu():

    while True:

        banner()

        heading("LOGIN SYSTEM")

        print("1 Register")

        print("2 Login")

        print("3 Change Password")

        print("4 Unlock User")

        print("0 Back")

        line()

        choice = input("Choice : ")

        if choice == "1":

            register()

        elif choice == "2":

            login()

        elif choice == "3":

            change_password()

        elif choice == "4":

            unlock_user()

        elif choice == "0":

            break

        else:

            warning("Invalid Choice")

            pause()