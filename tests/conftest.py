import os
import uuid
from typing import AsyncIterator

import pytest_asyncio
from httpx import AsyncClient
from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

APP_URL = os.getenv("APP_URL", "http://localhost:8000")

AUTHOR_1_ID = uuid.UUID("a1a1a1a1-a1a1-a1a1-a1a1-a1a1a1a1a1a1")
AUTHOR_1_NAME = "Лев Толстой"
AUTHOR_2_ID = uuid.UUID("b2b2b2b2-b2b2-b2b2-b2b2-b2b2b2b2b2b2")
AUTHOR_2_NAME = "Фёдор Достоевский"

DATABASE_URL = (
    f"postgresql+asyncpg://"
    f"{os.getenv('POSTGRES_USER', 'tz_user')}:{os.getenv('POSTGRES_PASSWORD', 'tz_password')}"
    f"@{os.getenv('POSTGRES_HOST', 'localhost')}:{os.getenv('POSTGRES_PORT', '5435')}"
    f"/{os.getenv('POSTGRES_DB', 'tz_db')}"
)


@pytest_asyncio.fixture(scope="session")
async def db_engine():
    engine = create_async_engine(DATABASE_URL)
    yield engine
    await engine.dispose()


@pytest_asyncio.fixture
async def db_session(db_engine) -> AsyncIterator[AsyncSession]:
    factory = async_sessionmaker(db_engine, class_=AsyncSession)
    async with factory() as session:
        yield session


@pytest_asyncio.fixture(autouse=True)
async def setup_and_cleanup(db_session: AsyncSession):
    try:
        await db_session.execute(text("TRUNCATE TABLE books CASCADE"))
        await db_session.commit()
    except Exception:
        await db_session.rollback()

    try:
        await db_session.execute(
            text("DELETE FROM authors WHERE id NOT IN (:id1, :id2)"),
            {"id1": AUTHOR_1_ID, "id2": AUTHOR_2_ID},
        )
        await db_session.commit()
    except Exception:
        await db_session.rollback()

    for author_id, name in [(AUTHOR_1_ID, AUTHOR_1_NAME), (AUTHOR_2_ID, AUTHOR_2_NAME)]:
        await db_session.execute(
            text(
                "INSERT INTO authors (id, name) VALUES (:id, :name) "
                "ON CONFLICT (id) DO NOTHING"
            ),
            {"id": author_id, "name": name},
        )
    await db_session.commit()

    yield


@pytest_asyncio.fixture
async def client() -> AsyncIterator[AsyncClient]:
    async with AsyncClient(base_url=f"{APP_URL}/api") as c:
        yield c
