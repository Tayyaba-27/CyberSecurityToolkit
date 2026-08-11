import hashlib
import base64
import os
from colorama import Fore
from activity_logger import write_log
from utils import *


# ------------------------------------------
# SHA256
# ------------------------------------------

def sha256_hash():

    heading("SHA256 HASH GENERATOR")

    text = input("Enter Text : ")

    result = hashlib.sha256(text.encode()).hexdigest()

    success("SHA256 Hash Generated")

    line()

    print(Fore.CYAN + result)

    write_log(
    "Cryptography",
    "SHA256 Generated",
    "Success"
        )

    pause()


# ------------------------------------------
# MD5
# ------------------------------------------

def md5_hash():

    heading("MD5 HASH GENERATOR")

    text = input("Enter Text : ")

    result = hashlib.md5(text.encode()).hexdigest()

    success("MD5 Hash Generated")

    warning("MD5 is NOT recommended for password storage.")

    line()

    print(Fore.CYAN + result)

    pause()


# ------------------------------------------
# SHA1
# ------------------------------------------

def sha1_hash():

    heading("SHA1 HASH GENERATOR")

    text = input("Enter Text : ")

    result = hashlib.sha1(text.encode()).hexdigest()

    success("SHA1 Hash Generated")

    warning("SHA1 is considered broken for security purposes.")

    line()

    print(Fore.CYAN + result)

    pause()


# ------------------------------------------
# Base64 Encode
# ------------------------------------------

def encode64():

    heading("BASE64 ENCODER")

    text = input("Enter Text : ")

    encoded = base64.b64encode(text.encode()).decode()

    success("Encoding Complete")

    line()

    print(Fore.CYAN + encoded)

    pause()


# ------------------------------------------
# Base64 Decode
# ------------------------------------------

def decode64():

    heading("BASE64 DECODER")

    try:

        text = input("Enter Base64 Text : ")

        decoded = base64.b64decode(text).decode()

        success("Decoded Successfully")

        line()

        print(Fore.GREEN + decoded)

    except:

        error("Invalid Base64 String")

    pause()


# ------------------------------------------
# Caesar Encrypt
# ------------------------------------------

def caesar_encrypt():

    heading("CAESAR CIPHER ENCRYPTION")

    text = input("Message : ")

    shift = int(input("Shift : "))

    encrypted = ""

    for ch in text:

        encrypted += chr(ord(ch) + shift)

    success("Encrypted")

    print(Fore.CYAN)

    print(encrypted)

    pause()


# ------------------------------------------
# Caesar Decrypt
# ------------------------------------------

def caesar_decrypt():

    heading("CAESAR CIPHER DECRYPTION")

    text = input("Encrypted Message : ")

    shift = int(input("Shift : "))

    decrypted = ""

    for ch in text:

        decrypted += chr(ord(ch) - shift)

    success("Decrypted")

    print(Fore.GREEN)

    print(decrypted)

    pause()


# ------------------------------------------
# File Hash
# ------------------------------------------

def file_hash():

    heading("FILE SHA256 HASH")

    filename = input("Enter File Name : ")

    if not os.path.exists(filename):

        error("File Not Found")

        pause()

        return

    with open(filename, "rb") as f:

        data = f.read()

    hash_value = hashlib.sha256(data).hexdigest()

    success("Hash Generated")

    line()

    print(hash_value)

    pause()


# ------------------------------------------
# Compare Hashes
# ------------------------------------------

def compare_hashes():

    heading("HASH COMPARISON")

    h1 = input("Hash 1 : ")

    h2 = input("Hash 2 : ")

    if h1 == h2:

        success("Hashes Match")

    else:

        error("Hashes Do NOT Match")

    pause()


# ------------------------------------------
# MENU
# ------------------------------------------

def hashing_menu():

    while True:

        banner()

        heading("CRYPTOGRAPHY TOOLS")

        print("1. SHA256 Hash")

        print("2. MD5 Hash")

        print("3. SHA1 Hash")

        print("4. Base64 Encode")

        print("5. Base64 Decode")

        print("6. Caesar Encrypt")

        print("7. Caesar Decrypt")

        print("8. File SHA256 Hash")

        print("9. Compare Hashes")

        print("0. Back")

        line()

        choice = input("Choose : ")

        if choice == "1":

            sha256_hash()

        elif choice == "2":

            md5_hash()

        elif choice == "3":

            sha1_hash()

        elif choice == "4":

            encode64()

        elif choice == "5":

            decode64()

        elif choice == "6":

            caesar_encrypt()

        elif choice == "7":

            caesar_decrypt()

        elif choice == "8":

            file_hash()

        elif choice == "9":

            compare_hashes()

        elif choice == "0":

            break

        else:

            warning("Invalid Choice")

            pause()