# Import CryptContext for password hashing
from passlib.context import CryptContext
# Import timedelta and datetime for time calculations
from datetime import timedelta, datetime
# Import jwt for token encoding/decoding
import jwt
# Import Config for JWT secret and algorithm
from src.config import Config
# Import uuid for unique token IDs
import uuid
# Import logging for error logging
import logging

# Create a password hashing context using bcrypt
passwd_context = CryptContext(schemes=["bcrypt"])

# Default access token expiry (in seconds)
ACCESS_TOKEN_EXPIRY = 3600  # 1 hour in seconds

# Hash a password (truncate to 72 chars for bcrypt safety)
def generate_hash_password(password: str) -> str:
    print("Password length before hashing:", len(password))  # Debug print
    password = password[:72]  # bcrypt only uses first 72 chars
    return passwd_context.hash(password)  # Return hashed password

# Verify a plain password against a hashed password
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return passwd_context.verify(plain_password, hashed_password)

# Create a JWT access or refresh token
def create_access_token(user_data: dict, expiry: timedelta = None, refresh: bool = False):
    payload = {}  # JWT payload dict

    payload['user'] = user_data  # Add user data to payload
    # Set expiration time as POSIX timestamp
    if expiry is not None:
        exp_time = datetime.now() + expiry  # Use custom expiry
    else:
        exp_time = datetime.now() + timedelta(seconds=ACCESS_TOKEN_EXPIRY)  # Default expiry
    payload['exp'] = int(exp_time.timestamp())  # JWT expects int timestamp
    payload['jti'] = str(uuid.uuid4())  # Unique token ID

    payload['refresh'] = refresh  # Mark if this is a refresh token

    token = jwt.encode(
        payload=payload,  # JWT payload
        key=Config.JWT_SECRET_KEY,  # Secret key
        algorithm=Config.JWT_ALGORITHM  # Algorithm (e.g., HS256)
    )
    return token  # Return encoded JWT

# Decode a JWT token and return its payload
def decode_token(token: str) -> dict:
    try:
        token_data = jwt.decode(
            jwt=token,  # Token string
            key=Config.JWT_SECRET_KEY,  # Secret key
            algorithms=[Config.JWT_ALGORITHM]  # Allowed algorithms
        )
        return token_data  # Return decoded payload
    except jwt.PyJWTError as e:
        logging.exception(e)  # Log error
        return None  # Return None if decoding fails