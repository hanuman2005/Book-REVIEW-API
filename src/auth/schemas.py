# Import datetime for timestamp fields
from datetime import datetime
# Import BaseModel and Field for Pydantic models
from pydantic import BaseModel, Field
# Import uuid for unique user IDs
import uuid

# Model for user creation requests
class UserCreateModel(BaseModel):
    first_name: str = Field(max_length=20)  # User's first name
    last_name: str = Field(max_length=20)  # User's last name
    username: str = Field(max_length=8)  # Username (max 8 chars)
    email: str = Field(max_length=40)  # Email address
    password: str = Field(min_length=8)  # Password (min 8 chars)

# Model for user data returned in responses
class UserModel(BaseModel):
    uid: uuid.UUID  # Unique user ID
    username: str  # Username
    email: str  # Email address
    first_name: str = Field(default=None)  # First name
    last_name: str = Field(default=None)  # Last name
    is_verified: bool  # Email verification status
    hashed_password: str = Field(exclude=True)  # Hashed password (excluded from output)
    created_at: datetime  # Account creation timestamp
    updated_at: datetime  # Last update timestamp

# Model for user login requests
class UserLoginModel(BaseModel):
    email: str = Field(max_length=40)  # Email address
    password: str = Field(min_length=8)  # Password