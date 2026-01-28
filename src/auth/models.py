# Import SQLModel, Field, and Column for ORM model definition
from sqlmodel import SQLModel, Field, Column
# Import PostgreSQL dialects for UUID and TIMESTAMP
import sqlalchemy.dialects.postgresql as pg
# Import uuid for unique user IDs
import uuid
# Import datetime for timestamp fields
from datetime import datetime

# Define the User model/table
class User(SQLModel, table=True):
    __tablename__ = "users"  # Table name in the database

    # Unique user ID (UUID primary key)
    uid: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID,  # Use PostgreSQL UUID type
            primary_key=True,  # Set as primary key
            nullable=False,  # Cannot be null
            default=uuid.uuid4  # Default value is a new UUID
        )
    )
    username: str  # Username field
    email: str  # Email field
    first_name: str  # First name
    last_name: str  # Last name
    is_verified: bool = Field(default=False)  # Email verification status
    hashed_password: str = Field(exclude=True)  # Hashed password (excluded from output)
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP(timezone=True), default=datetime.now))  # Creation timestamp
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP(timezone=True), default=datetime.now))  # Update timestamp

    # String representation for debugging
    def __repr__(self):
        return f"<User {self.username}>"