from passlib.context import CryptContext
import hashlib

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    # 🔥 convert to fixed length
    password = hashlib.sha256(password.encode()).hexdigest()
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str):
    password = hashlib.sha256(password.encode()).hexdigest()
    return pwd_context.verify(password, hashed)