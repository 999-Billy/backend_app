from passlib.context import CryptContext
import logging

logging.basicConfig(level=logging.INFO)  # For debug warnings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    # Truncate to 72 bytes if longer (bcrypt limit)
    encoded = password.encode('utf-8')
    if len(encoded) > 72:
        logging.warning("Password truncated to 72 bytes for bcrypt compatibility")
        password = encoded[:72].decode('utf-8', errors='ignore')
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    # Truncate for verify too, to match hash behavior
    encoded = plain_password.encode('utf-8')
    if len(encoded) > 72:
        plain_password = encoded[:72].decode('utf-8', errors='ignore')
    return pwd_context.verify(plain_password, hashed_password)