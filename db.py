from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

DB_URL = "sqlite+"

engine: AsyncEngine = create_async_engine(url=DB_URL)

session: async_sessionmaker[AsyncSession] = async_sessionmaker[AsyncSession(engine)]

class Base(DeclarativeBase): ...
    
from my_project.models import User

async def init_db() -> None:
    async with engine.begin() as conn:
        conn.run_sync(fn=Base.metadata.create_all)
    