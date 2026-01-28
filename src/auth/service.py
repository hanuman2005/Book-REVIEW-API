# Import User model for database operations
from .models import User
# Import AsyncSession for async DB sessions
from sqlmodel.ext.asyncio.session import AsyncSession
# Import select for building SQL queries
from sqlmodel import select
# Import user creation schema
from .schemas import UserCreateModel
# Import password hashing utility
from .utils import generate_hash_password

# Service class for authentication-related DB operations
class AuthService:
    # Get a user by email from the database
    async def get_user(self, email: str, session: AsyncSession):
        statement = select(User).where(User.email == email)  # Build query
        result = await session.exec(statement)  # Execute query
        user = result.first()  # Get first result
        return user  # Return user or None

    # Check if a user exists by email
    async def user_exists(self, email, session: AsyncSession):
        user = await self.get_user(email, session)  # Reuse get_user
        return user is not None  # Return True if user exists

    # Create a new user in the database
    async def create_user(self, user_data: UserCreateModel, session: AsyncSession):
        user_data_dict = user_data.model_dump()  # Convert Pydantic model to dict
        new_user = User(**user_data_dict)  # Create User instance
        new_user.hashed_password = generate_hash_password(user_data.password)  # Hash password
        session.add(new_user)  # Add to session
        await session.commit()  # Commit transaction
        return new_user  # Return created user