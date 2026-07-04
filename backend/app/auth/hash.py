from pwdlib import PasswordHash

pwd_hash = PasswordHash.recommended()

def create_hash(password :str):
    return pwd_hash.hash(password)

def verify_hash(password : str , hash_password :str):
    return pwd_hash.verify(password,hash_password)