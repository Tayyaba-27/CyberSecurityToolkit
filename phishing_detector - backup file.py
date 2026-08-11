"""
===========================================================
PHISHING EMAIL DETECTOR
Cyber Security Toolkit
===========================================================
"""

import re

from colorama import Fore

from utils import *
from activity_logger import write_log


# ----------------------------------------------------
# Detect Phishing
# ----------------------------------------------------

def phishing_detector():

    banner()

    heading("PHISHING EMAIL ANALYZER")

    print("Paste the email below.")
    print("When finished, type END on a new line.\n")

    lines = []

    while True:

        line = input()

        if line.upper() == "END":
            break

        lines.append(line)

    email = "\n".join(lines)

    score = 0

    reasons = []

    recommendations = []

    # -----------------------------------
    # Urgent Words
    # -----------------------------------

    urgent_words = [
        "urgent",
        "immediately",
        "verify",
        "suspend",
        "limited time",
        "act now",
        "click now",
        "security alert",
        "account locked",
        "expired"
    ]

    for word in urgent_words:

        if word.lower() in email.lower():

            score += 15

            reasons.append(
                f'Urgent phrase detected: "{word}"'
            )

    # -----------------------------------
    # Password Requests
    # -----------------------------------

    password_words = [
        "password",
        "otp",
        "pin",
        "credit card",
        "bank account",
        "cvv"
    ]

    for word in password_words:

        if word.lower() in email.lower():

            score += 20

            reasons.append(
                f"Sensitive information requested ({word})"
            )

    # -----------------------------------
    # Links
    # -----------------------------------

    links = re.findall(r'https?://\S+', email)

    if len(links) > 0:

        score += 15

        reasons.append("Contains clickable link(s)")

    # -----------------------------------
    # Generic Greeting
    # -----------------------------------

    greetings = [
        "dear customer",
        "dear user",
        "dear client",
        "hello user"
    ]

    for g in greetings:

        if g in email.lower():

            score += 10

            reasons.append("Generic greeting used")

    # -----------------------------------
    # Too Many Exclamation Marks
    # -----------------------------------

    if email.count("!") >= 3:

        score += 10

        reasons.append("Too many exclamation marks")

    # -----------------------------------
    # ALL CAPS
    # -----------------------------------

    words = email.split()

    capitals = 0

    for w in words:

        if len(w) > 4 and w.isupper():

            capitals += 1

    if capitals >= 3:

        score += 10

        reasons.append("Excessive capital letters")

    # -----------------------------------
    # Risk Limit
    # -----------------------------------

    if score > 100:

        score = 100

    # -----------------------------------
    # Recommendations
    # -----------------------------------

    if score >= 60:

        recommendations.append("Do NOT click links.")
        recommendations.append("Verify sender identity.")
        recommendations.append("Report email to administrator.")
        recommendations.append("Delete suspicious message.")

    elif score >= 30:

        recommendations.append("Be cautious.")
        recommendations.append("Verify before responding.")

    else:

        recommendations.append("No major phishing indicators detected.")

    # -----------------------------------
    # Report
    # -----------------------------------

    heading("ANALYSIS REPORT")

    print()

    print(Fore.CYAN + f"Risk Score : {score}/100")

    print()

    if score >= 70:

        print(Fore.RED + "Threat Level : HIGH")

    elif score >= 40:

        print(Fore.YELLOW + "Threat Level : MEDIUM")

    else:

        print(Fore.GREEN + "Threat Level : LOW")

    print()

    print(Fore.YELLOW + "Reasons")
    print("-" * 50)

    if len(reasons) == 0:

        print("No suspicious indicators found.")

    else:

        for r in reasons:

            print("•", r)

    print()

    print(Fore.GREEN + "Recommendations")
    print("-" * 50)

    for r in recommendations:

        print("•", r)

    write_log(
        "Phishing Detector",
        "Email Analyzed",
        "Success"
    )

    pause()


# ----------------------------------------------------
# Menu
# ----------------------------------------------------

def phishing_menu():

    while True:

        banner()

        heading("PHISHING EMAIL DETECTOR")

        print("1. Analyze Email")
        print("0. Back")

        line()

        choice = input("Choose : ")

        if choice == "1":

            phishing_detector()

        elif choice == "0":

            break

        else:

            warning("Invalid Choice")

            pause()