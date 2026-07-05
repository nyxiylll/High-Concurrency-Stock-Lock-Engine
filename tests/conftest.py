import pytest
import httpx
import pytest_asyncio
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker 
from sqlalchemy.pool import StaticPool
from backend.database.database import Base, get_session as get_db
import backend.database.models
from backend.app.main import app


DATABASE_URL = "sqlite+aiosqlite:///./test.db"

engine = create_async_engine(DATABASE_URL,
                            echo=True, 
                            poolclass=StaticPool,
                            connect_args={"check_same_thread":False})

testing_session = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)


@pytest_asyncio.fixture(scope="session",autouse=True)
async def init_test_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def get_session():
    async with testing_session() as session:
        yield session
        await session.execute(text("DELETE FROM users;"))
        await session.commit()

@pytest_asyncio.fixture
async def client(get_session):

    app.dependency_overrides[get_db] = lambda : get_session
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app),base_url="http://test") as async_client:
        yield async_client 

    app.dependency_overrides.clear()
