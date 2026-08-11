"""
==========================================================
ACTIVITY LOGGER
Cyber Security Toolkit
==========================================================
"""

import json
import os
import datetime

from utils import *

LOG_FILE = "data/activity_log.json"


# ----------------------------------------------------
# Initialize
# ----------------------------------------------------

def initialize():

    if not os.path.exists(LOG_FILE):

        with open(LOG_FILE, "w") as f:

            json.dump([], f)


# ----------------------------------------------------
# Load Logs
# ----------------------------------------------------

def load_logs():

    initialize()

    with open(LOG_FILE, "r") as f:

        return json.load(f)


# ----------------------------------------------------
# Save Logs
# ----------------------------------------------------

def save_logs(logs):

    with open(LOG_FILE, "w") as f:

        json.dump(logs, f, indent=4)


# ----------------------------------------------------
# Write Event
# ----------------------------------------------------

def write_log(module, action, status):

    logs = load_logs()

    logs.append({

        "Date": datetime.datetime.now().strftime("%d-%m-%Y"),

        "Time": datetime.datetime.now().strftime("%H:%M:%S"),

        "Module": module,

        "Action": action,

        "Status": status

    })

    save_logs(logs)


# ----------------------------------------------------
# View Logs
# ----------------------------------------------------

def view_logs():

    heading("ACTIVITY LOGS")

    logs = load_logs()

    if len(logs) == 0:

        warning("No Logs Found")

        pause()

        return

    print()

    for i, log in enumerate(logs, start=1):

        print(f"{i}. [{log['Date']} {log['Time']}]")
        print(f"   Module : {log['Module']}")
        print(f"   Action : {log['Action']}")
        print(f"   Status : {log['Status']}")
        print("-" * 60)

    pause()


# ----------------------------------------------------
# Clear Logs
# ----------------------------------------------------

def clear_logs():

    heading("CLEAR LOGS")

    choice = input("Delete ALL logs? (y/n): ").lower()

    if choice == "y":

        save_logs([])

        success("All Logs Deleted")

    else:

        warning("Operation Cancelled")

    pause()


# ----------------------------------------------------
# Generate Report
# ----------------------------------------------------

def report():

    heading("SECURITY REPORT")

    logs = load_logs()

    print()

    print("Total Security Events :", len(logs))

    success_events = 0
    failed_events = 0

    modules = {}

    for item in logs:

        if item["Status"].lower() == "success":

            success_events += 1

        else:

            failed_events += 1

        module = item["Module"]

        modules[module] = modules.get(module, 0) + 1

    print("Successful Events    :", success_events)

    print("Failed Events        :", failed_events)

    print()

    print("Activity By Module")

    print("-" * 40)

    for module, count in modules.items():

        print(f"{module:25} {count}")

    pause()


# ----------------------------------------------------
# Menu
# ----------------------------------------------------

def logger_menu():

    while True:

        banner()

        heading("SECURITY EVENT LOGGER")

        print("1. View Activity Logs")
        print("2. Generate Security Report")
        print("3. Clear Logs")
        print("0. Back")

        line()

        choice = input("Choose : ")

        if choice == "1":

            view_logs()

        elif choice == "2":

            report()

        elif choice == "3":

            clear_logs()

        elif choice == "0":

            break

        else:

            warning("Invalid Choice")

            pause()