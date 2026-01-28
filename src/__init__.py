from fastapi import FastAPI
from src.books.routes import book_router
from src.auth.routes import auth_router
from contextlib import asynccontextmanager
from src.db.main import init_db


@asynccontextmanager    #Decorator to create async context managers (async with)
async def lifespan(app: FastAPI):
    print("Server is starting up...")
    await init_db()    # Create tables on startup
    yield              # App runs here
    print("Server is shutting down...")


version = "v1"

app = FastAPI(
    title="Bookly",
    description="A REST API for a book review web service",
    version=version,
    lifespan=lifespan   # tells FastAPI to run your startup/shutdown code.
)

app.include_router(book_router,prefix=f"/api/{version}/books",tags=["books"])
app.include_router(auth_router,prefix=f"/api/{version}/auth",tags=["auth"])
