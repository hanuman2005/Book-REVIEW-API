# SQLModel: Combines SQLAlchemy (database ORM) + Pydantic (validation) into one library
# create_engine: Creates a connection pool to the database
from sqlmodel import SQLModel, create_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker


# AsyncEngine: Wrapper that enables async/await support for database operations
from sqlalchemy.ext.asyncio import AsyncEngine

# Config: Our settings object that contains DATABASE_URL loaded from .env file
from src.config import Config

# Create the async database engine
async_engine = AsyncEngine(
    # create_engine() creates the underlying synchronous engine
    create_engine(
        url=Config.DATABASE_URL,  # PostgreSQL connection string from .env file
        echo=True                  # When True, logs all SQL statements to console (disable in production)
    )
)


# Function to initialize the database (create tables)
async def init_db():
    # engine.begin() opens a connection and starts a transaction
    # 'async with' ensures the connection is properly closed after use
    async with async_engine.begin() as conn:
        # Import Book model here to avoid circular imports
        # This registers the Book table with SQLModel's metadata
        from src.books.models import Book
        
        # run_sync() runs synchronous code (create_all) in async context
        # SQLModel.metadata.create_all creates all tables that don't exist yet
        # It reads all models that inherit from SQLModel with table=True
        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session() -> AsyncSession:
    Session=sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=False
    )

    async with Session() as session:
        yield session
