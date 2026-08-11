from utils import *
from activity_logger import write_log
import random
import string


# -----------------------------------------
# Password Generator
# -----------------------------------------

def password_generator():

    heading("PASSWORD GENERATOR")

    try:

        length = int(input("Password Length : "))

    except:

        error("Invalid Number")

        pause()

        return

    chars = string.ascii_letters
    chars += string.digits
    chars += "!@#$%^&*()_+=<>?"

    password = ""

    for i in range(length):

        password += random.choice(chars)

# Record the event

        write_log(
            "Password Tools",
            "Password Generated",
            "Success"
    )
    success("Generated Password")

    print(Fore.CYAN)

    print(password)



pause()


# -----------------------------------------
# Password Strength
# -----------------------------------------

def password_strength():

    heading("PASSWORD STRENGTH ANALYZER")

    password = input("Enter Password : ")

    score = 0

    upper = 0
    lower = 0
    digits = 0
    special = 0

    for c in password:

        if c.isupper():
            upper += 1

        elif c.islower():
            lower += 1

        elif c.isdigit():
            digits += 1

        else:
            special += 1

    if len(password) >= 8:
        score += 20

    if upper:
        score += 20

    if lower:
        score += 20

    if digits:
        score += 20

    if special:
        score += 20

    print()

    line()

    print("Length              :", len(password))
    print("Uppercase Letters   :", upper)
    print("Lowercase Letters   :", lower)
    print("Numbers             :", digits)
    print("Special Characters  :", special)

    line()

    print("Security Score      :", score, "/100")

    if score == 100:

        print(Fore.GREEN + "\n★★★★★ VERY STRONG")

    elif score >= 80:

        print(Fore.GREEN + "\n★★★★ STRONG")

    elif score >= 60:

        print(Fore.YELLOW + "\n★★★ MEDIUM")

    elif score >= 40:

        print(Fore.RED + "\n★★ WEAK")

    else:

        print(Fore.RED + "\n★ VERY WEAK")


    write_log(
    "Password Tools",
    "Password Strength Checked",
    "Success"
)

    pause()


# -----------------------------------------
# Menu
# -----------------------------------------

def password_menu():

    while True:

        banner()

        heading("PASSWORD SECURITY TOOLS")

        print("1. Password Generator")

        print("2. Password Strength Analyzer")

        print("0. Back")

        line()

        choice = input("Choose : ")

        if choice == "1":

            password_generator()

        elif choice == "2":

            password_strength()

        elif choice == "0":

            break

        else:

            warning("Invalid Choice")

            pause()