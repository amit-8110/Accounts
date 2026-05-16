from pwdlib import PasswordHash
import secrets

password_hash = PasswordHash.recommended()


def _password_hash(password: str):
    hashed = password_hash.hash(
        password
    )
    
    return hashed


def _verify_password_hash(password: str, hashed: str):
    matched = password_hash.verify(password=password, hash=hashed)
    
    return matched
    

def _create_random_hash(byte: int = 32):
        return secrets.token_hex(byte)
    
