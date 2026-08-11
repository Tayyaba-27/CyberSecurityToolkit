"""
==========================================================
DIGITAL FORENSICS MODULE
Cyber Security Toolkit
==========================================================
"""

import hashlib
import os
import json
from activity_logger import write_log
from colorama import Fore
from tabulate import tabulate

from utils import *

DATABASE = "data/file_hashes.json"


# --------------------------------------------------------
# Create database if not exists
# --------------------------------------------------------

def initialize_database():

    if not os.path.exists(DATABASE):

        with open(DATABASE, "w") as f:

            json.dump({}, f)


# --------------------------------------------------------
# Load database
# --------------------------------------------------------

def load_database():

    initialize_database()

    with open(DATABASE, "r") as f:

        return json.load(f)


# --------------------------------------------------------
# Save database
# --------------------------------------------------------

def save_database(data):

    with open(DATABASE, "w") as f:

        json.dump(data, f, indent=4)


# --------------------------------------------------------
# Calculate SHA256
# --------------------------------------------------------

def calculate_hash(filename):

    sha = hashlib.sha256()

    with open(filename, "rb") as file:

        while True:

            chunk = file.read(4096)

            if not chunk:

                break

            sha.update(chunk)

    return sha.hexdigest()


# --------------------------------------------------------
# Register File
# --------------------------------------------------------

def register_file():

    heading("REGISTER FILE")

    filename = input("Enter File Path : ")

    if not os.path.exists(filename):

        error("File Not Found")

        pause()

        return

    hash_value = calculate_hash(filename)

    database = load_database()

    database[filename] = hash_value

    save_database(database)

    success("File Registered Successfully")

    print()

    print(Fore.GREEN + hash_value)

    pause()


# --------------------------------------------------------
# Verify Integrity
# --------------------------------------------------------

def verify_file():

    heading("VERIFY FILE INTEGRITY")

    filename = input("Enter File Path : ")

    database = load_database()

    if filename not in database:

        error("File Not Registered")

        pause()

        return

    current_hash = calculate_hash(filename)

    saved_hash = database[filename]

    table = [

        ["Saved Hash", saved_hash],

        ["Current Hash", current_hash]

    ]

    print(tabulate(table,
                   headers=["Property", "Value"],
                   tablefmt="fancy_grid"))

    print()

    if current_hash == saved_hash:

        success("File Integrity VERIFIED")

    else:

        error("WARNING!")

        error("File Has Been Modified!")


    write_log(
    "Digital Forensics",
    "File Integrity Verified",
    "Success"
    )

    pause()


# --------------------------------------------------------
# Show Registered Files
# --------------------------------------------------------

def show_registered():

    heading("REGISTERED FILES")

    database = load_database()

    rows = []

    count = 1

    for file in database:

        rows.append([count, file])

        count += 1

    if len(rows) == 0:

        warning("No Files Registered")

    else:

        print(tabulate(rows,
                       headers=["#", "Registered File"],
                       tablefmt="rounded_grid"))

    pause()


# --------------------------------------------------------
# Delete Registered File
# --------------------------------------------------------

def remove_file():

    heading("REMOVE REGISTERED FILE")

    database = load_database()

    filename = input("Enter File Path : ")

    if filename in database:

        del database[filename]

        save_database(database)

        success("File Removed")

    else:

        error("File Not Found")

    pause()


# --------------------------------------------------------
# Menu
# --------------------------------------------------------

def forensics_menu():

    while True:

        banner()

        heading("DIGITAL FORENSICS")

        print("1. Register File")

        print("2. Verify File Integrity")

        print("3. Show Registered Files")

        print("4. Remove Registered File")

        print("0. Back")

        line()

        choice = input("Choose : ")

        if choice == "1":

            register_file()

        elif choice == "2":

            verify_file()

        elif choice == "3":

            show_registered()

        elif choice == "4":

            remove_file()

        elif choice == "0":

            break

        else:

            warning("Invalid Choice")

            pause()