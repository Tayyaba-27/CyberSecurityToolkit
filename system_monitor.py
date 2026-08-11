"""
==========================================================
SOC DASHBOARD
Cyber Security Toolkit
==========================================================
"""

import os
import time
import random
import datetime
import socket
import platform

import psutil

from colorama import Fore
from utils import *


# -------------------------------------------------------
# Clear Screen
# -------------------------------------------------------

def cls():

    os.system("cls" if os.name == "nt" else "clear")


# -------------------------------------------------------
# Threat Level
# -------------------------------------------------------

def calculate_threat(failed, alerts):

    score = failed + alerts

    if score < 5:
        return "LOW", Fore.GREEN

    elif score < 10:
        return "MEDIUM", Fore.YELLOW

    elif score < 18:
        return "HIGH", Fore.RED

    else:
        return "CRITICAL", Fore.RED


# -------------------------------------------------------
# Dashboard
# -------------------------------------------------------

def dashboard():

    while True:

        cls()

        print(Fore.CYAN + "="*75)
        print(Fore.GREEN + "              SECURITY OPERATIONS CENTER")
        print(Fore.CYAN + "="*75)

        hostname = socket.gethostname()

        cpu = psutil.cpu_percent(interval=1)

        ram = psutil.virtual_memory().percent

        disk = psutil.disk_usage("/").percent

        users = len(psutil.users())

        processes = len(psutil.pids())

        connections = len(psutil.net_connections())

        failed_logins = random.randint(0,12)

        firewall_alerts = random.randint(0,8)

        blocked_ips = random.randint(0,20)

        malware = random.choice(["NO","NO","NO","YES"])

        ransomware = random.choice(["NO","NO","NO","NO","YES"])

        threat, color = calculate_threat(
            failed_logins,
            firewall_alerts
        )

        print()
        print("Current Time      :", datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
        print("Hostname          :", hostname)
        print("Operating System  :", platform.system())
        print()

        print(Fore.YELLOW + "-"*75)

        print("CPU Usage         :", cpu,"%")
        print("RAM Usage         :", ram,"%")
        print("Disk Usage        :", disk,"%")
        print("Running Processes :", processes)
        print("Logged Users      :", users)
        print("Connections       :", connections)

        print(Fore.YELLOW + "-"*75)

        print("Failed Logins     :", failed_logins)
        print("Firewall Alerts   :", firewall_alerts)
        print("Blocked IPs       :", blocked_ips)
        print("Malware Detected  :", malware)
        print("Ransomware Alert  :", ransomware)

        print(Fore.YELLOW + "-"*75)

        print(color + "Threat Level      :", threat)

        print(Fore.CYAN + "="*75)

        print()
        print(Fore.WHITE + "Refreshing every 3 seconds...")
        print("Press CTRL + C to return.")

        time.sleep(3)


# -------------------------------------------------------
# Menu
# -------------------------------------------------------

def monitor_menu():

    try:

        dashboard()

    except KeyboardInterrupt:

        success("Returning to Main Menu")

        pause()