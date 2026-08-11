"""
===========================================================
NETWORK TOOLS MODULE
Cyber Security Toolkit
===========================================================
"""

import socket
import platform
import psutil
import uuid
import subprocess
from activity_logger import write_log
from colorama import Fore
from tabulate import tabulate

from utils import *


# ----------------------------------------------------------
# HOST INFORMATION
# ----------------------------------------------------------

def host_information():

    heading("HOST INFORMATION")

    hostname = socket.gethostname()

    try:
        ip = socket.gethostbyname(hostname)
    except:
        ip = "Unavailable"

    mac = ':'.join(("%012X" % uuid.getnode())[i:i+2] for i in range(0,12,2))

    table = [

        ["Hostname", hostname],

        ["IP Address", ip],

        ["MAC Address", mac],

        ["Operating System", platform.system()],

        ["OS Version", platform.version()],

        ["Machine", platform.machine()],

        ["Processor", platform.processor()],

        ["Python Version", platform.python_version()]

    ]

    print(tabulate(table, headers=["Property","Value"], tablefmt="fancy_grid"))

    pause()


# ----------------------------------------------------------
# CPU & MEMORY
# ----------------------------------------------------------

def system_usage():

    heading("SYSTEM RESOURCE MONITOR")

    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()

    disk = psutil.disk_usage('/')

    table = [

        ["CPU Usage", str(cpu)+" %"],

        ["RAM Usage", str(memory.percent)+" %"],

        ["Available RAM", str(round(memory.available/1024/1024))+" MB"],

        ["Disk Usage", str(disk.percent)+" %"]

    ]

    print(tabulate(table, headers=["Resource","Value"], tablefmt="rounded_grid"))

    pause()


# ----------------------------------------------------------
# OPEN CONNECTIONS
# ----------------------------------------------------------

def network_connections():

    heading("ACTIVE NETWORK CONNECTIONS")

    connections = psutil.net_connections()

    table = []

    count = 0

    for conn in connections:

        if conn.laddr:

            local = f"{conn.laddr.ip}:{conn.laddr.port}"

        else:

            local = "-"

        if conn.raddr:

            remote = f"{conn.raddr.ip}:{conn.raddr.port}"

        else:

            remote = "-"

        table.append([count+1, local, remote, conn.status])

        count += 1

        if count >= 15:
            break

    print(tabulate(table,
                   headers=["#","Local","Remote","Status"],
                   tablefmt="grid"))

    pause()


# ----------------------------------------------------------
# PING HOST
# ----------------------------------------------------------

def ping_host():

    heading("PING TEST")

    host = input("Enter Host (example google.com): ")

    try:

        subprocess.run(["ping","-n","4",host])

    except:

        error("Unable to Ping.")

    pause()


# ----------------------------------------------------------
# DNS LOOKUP
# ----------------------------------------------------------

def dns_lookup():

    heading("DNS LOOKUP")

    domain = input("Enter Domain : ")

    try:

        ip = socket.gethostbyname(domain)

        success("Domain Found")

        print()

        print(Fore.GREEN+"IP Address :",ip)

    except:

        error("Invalid Domain")

    pause()


# ----------------------------------------------------------
# LOCAL PORT SCANNER
# ----------------------------------------------------------

def port_scanner():

    heading("LOCALHOST PORT SCANNER")

    host = "127.0.0.1"

    common_ports = [

        20,21,22,23,25,

        53,80,110,135,

        139,143,443,

        445,3306,3389,

        8080

    ]

    results=[]

    loading("Scanning Ports")

    for port in common_ports:

        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

        s.settimeout(0.5)

        result=s.connect_ex((host,port))

        if result==0:

            status="OPEN"

        else:

            status="CLOSED"

        results.append([port,status])

        s.close()

    print(tabulate(results,

                   headers=["Port","Status"],

                   tablefmt="heavy_grid"))


    write_log(
    "Network",
    "Localhost Port Scan",
    "Success"
        )


    pause()


# ----------------------------------------------------------
# MENU
# ----------------------------------------------------------

def network_menu():

    while True:

        banner()

        heading("NETWORK TOOLS")

        print("1. Host Information")

        print("2. CPU / RAM Monitor")

        print("3. Active Network Connections")

        print("4. Ping Host")

        print("5. DNS Lookup")

        print("6. Localhost Port Scanner")

        print("0. Back")

        line()

        choice=input("Choose : ")

        if choice=="1":

            host_information()

        elif choice=="2":

            system_usage()

        elif choice=="3":

            network_connections()

        elif choice=="4":

            ping_host()

        elif choice=="5":

            dns_lookup()

        elif choice=="6":

            port_scanner()

        elif choice=="0":

            break

        else:

            warning("Invalid Choice")

            pause()