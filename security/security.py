# Handles password hashing and JWT authentication logic

from passlib.context import CryptContext  # secure password hashing system (bcrypt wrapper)
from jose import jwt, JWTError  # JWT encoding/decoding system
from datetime import datetime, timedelta  # used for token expiration time

# -------------------------
# PASSWORD HASHING SETUP
# -------------------------

pwd_context = CryptContext(
    schemes=["bcrypt"],  # hashing algorithm
    deprecated="auto"     # automatically deprecates weak schemes if upgraded
)

def hash_password(password: str):
    """
    Converts plain password into a secure hashed version.
    """
    # bcrypt limitation protection (prevents silent truncation)
    if len(password.encode("utf-8")) > 72:
        raise ValueError("Password too long for bcrypt (max 72 bytes)")

    # returns hashed password
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str):
    """
    Compares plain password with hashed password.
    Returns True if they match.
    """
    return pwd_context.verify(plain, hashed)

# -------------------------
# JWT CONFIGURATION
# -------------------------

SECRET_KEY = "supersecret"  # ⚠️ in production: must be env variable
ALGORITHM = "HS256"         # hashing algorithm for JWT
ACCESS_TOKEN_MINUTES = 30   # token lifetime

def create_access_token(data: dict):
    """
    Creates a signed JWT token containing user identity.
    """

    to_encode = data.copy()  # avoid mutating original input

    # token expiration time
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_MINUTES)

    # embed expiration inside token payload
    to_encode.update({"exp": expire})

    # encode and return JWT
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)