from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.db_models import Base

DATABASE_URL = "sqlite+aiosqlite:///example.db"
engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def init_models():
    # begin() открывает транзакцию
    async with engine.begin() as conn:
        # run_sync выполняет синхронную функцию в отдельном потоке внутри пула
        await conn.run_sync(Base.metadata.create_all)

