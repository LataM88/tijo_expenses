"""Integration test fixtures.

Every test receives a `TestClient` wired to a fresh in-memory SQLite database,
so the full HTTP -> router -> service -> ORM -> database flow is exercised
without touching the PostgreSQL instance used by the application.
"""

from collections.abc import Iterator
from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

IN_MEMORY_DATABASE_URL = "sqlite://"


def _sqlite_now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")


def _configure_sqlite_connection(dbapi_connection, _connection_record) -> None:
    """Align SQLite behaviour with PostgreSQL features used by the models."""
    dbapi_connection.execute("PRAGMA foreign_keys=ON")
    dbapi_connection.create_function("now", 0, _sqlite_now)


def _create_test_engine() -> Engine:
    engine = create_engine(
        IN_MEMORY_DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    event.listen(engine, "connect", _configure_sqlite_connection)
    return engine


@pytest.fixture
def test_engine() -> Iterator[Engine]:
    engine = _create_test_engine()
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture
def client(test_engine: Engine) -> Iterator[TestClient]:
    session_factory = sessionmaker(bind=test_engine, autocommit=False, autoflush=False)

    def override_get_db() -> Iterator[Session]:
        session = session_factory()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
