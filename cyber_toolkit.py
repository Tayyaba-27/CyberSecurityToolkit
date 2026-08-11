from login_system import login_menu
from utils import *
from password_tools import password_menu
from hashing_tools import hashing_menu
from network_info import network_menu
from file_integrity import forensics_menu
from system_monitor import monitor_menu
from activity_logger import logger_menu
from phishing_detector import phishing_menu


def main_menu():

    while True:

        banner()

        print(Fore.CYAN + "MAIN MENU\n")

        print(Fore.GREEN + "1. Password Security Tools")
        print("2. Login System")
        print("3. Cryptography Tools")
        print("4. Digital Forensics")
        print("5. File Integrity")
        print("6. SOC Dashboard")
        print("7. Security Event Logger")
        print("8. Phishing Detector")
        print("9. Cyber Security Quiz")
        print("10. Secure Notes Vault")
        print("0. Exit")

        line()

        choice = input(Fore.YELLOW + "Select Option : ")

        if choice == "1":
            password_menu()
        

        elif choice=="2":

            login_menu()


        elif choice == "3":
            hashing_menu()


        elif choice=="4":
            network_menu()

        elif choice == "5":
            forensics_menu()

        elif choice == "6":

            monitor_menu()

        elif choice == "7":
            logger_menu()

        elif choice == "8":

            phishing_menu()


        elif choice == "0":

            loading("Closing Toolkit")

            success("Thank you for using Cyber Security Toolkit")

            break

        else:

            warning("This module is coming soon.")

            pause()

if __name__ == "__main__":

    loading("Loading Modules")

    main_menu()