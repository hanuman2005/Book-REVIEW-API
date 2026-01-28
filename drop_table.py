import asyncio
from sqlalchemy import text
from src.db.main import async_engine

async def drop_table():
    async with async_engine.begin() as conn:
        await conn.execute(text("DROP TABLE IF EXISTS books"))
        print("✅ Table 'books' dropped successfully!")

if __name__ == "__main__":
    asyncio.run(drop_table())
