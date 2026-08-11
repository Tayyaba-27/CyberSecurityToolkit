"""
===========================================================
Cyber Security Toolkit
Utility Module
===========================================================
"""

import os
import time
from colorama import Fore, Style, init
from pyfiglet import Figlet
from tqdm import tqdm

init(autoreset=True)


# -------------------------------------------------------
# Clear Screen
# -------------------------------------------------------

def clear():
    os.system("cls" if os.name == "nt" else "clear")


# -------------------------------------------------------
# Big Banner
# -------------------------------------------------------

def banner():

    clear()

    fig = Figlet(font="slant")

    print(Fore.CYAN)

    print(fig.renderText("Cyber Toolkit"))

    print(Fore.YELLOW + "=" * 70)

    print(Fore.GREEN + "          Cyber Security Toolkit v1.0")

    print(Fore.WHITE + "        Developed for Educational Purpose")

    print(Fore.YELLOW + "=" * 70)

    print()


# -------------------------------------------------------
# Loading Animation
# -------------------------------------------------------

def loading(message="Loading"):

    print()

    for _ in tqdm(range(100),
                  desc=message,
                  ncols=70):

        time.sleep(0.01)

    print()


# -------------------------------------------------------
# Heading
# -------------------------------------------------------

def heading(text):

    print()

    print(Fore.CYAN + "=" * 70)

    print(Fore.YELLOW + text.center(70))

    print(Fore.CYAN + "=" * 70)

    print()


# -------------------------------------------------------
# Success
# -------------------------------------------------------

def success(text):

    print(Fore.GREEN + "\n[SUCCESS] " + text)


# -------------------------------------------------------
# Error
# -------------------------------------------------------

def error(text):

    print(Fore.RED + "\n[ERROR] " + text)


# -------------------------------------------------------
# Warning
# -------------------------------------------------------

def warning(text):

    print(Fore.YELLOW + "\n[WARNING] " + text)


# -------------------------------------------------------
# Pause
# -------------------------------------------------------

def pause():

    input(Fore.WHITE + "\nPress Enter to continue...")


# -------------------------------------------------------
# Menu Line
# -------------------------------------------------------

def line():

    print(Fore.CYAN + "-" * 70)