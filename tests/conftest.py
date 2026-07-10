"""Gemeinsame Test-Fixtures.

Teststrategie (Standard für alle Projekte aus diesem Template):

- Die Tests laufen gegen eine echte PostgreSQL (lokal: ``docker compose up -d db``,
  in der CI: Postgres-Service) — kein SQLite, damit Verhalten und Migrationen dem
  Produktionsstand entsprechen.
- ``db_session`` öffnet pro Test eine Transaktion und rollt sie am Ende zurück:
  jeder Test startet mit leerer Datenbank, nichts bleibt liegen.
- ``client`` ersetzt die ``get_db``-Dependency der App durch die Test-Session, damit
  API-Tests und direkte Service-Aufrufe dieselbe Transaktion sehen.

Verwendung:
- Service-Unit-Tests: ``def test_create(db_session): ...``
- API-Integrationstests: ``def test_endpoint(client): ...``
"""

import os
from collections.abc import Generator

os.environ.setdefault("DATABASE_URL", "postgresql://user:password@localhost:5432/appdb")
os.environ.setdefault("SECRET_KEY", "test-secret")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session

from app.db import get_db
from app.main import app
from app.models.base import Base


@pytest.fixture(scope="session")
def engine() -> Generator[Engine, None, None]:
    engine = create_engine(os.environ["DATABASE_URL"])
    # Tabellen direkt aus den Modellen anlegen — Tests brauchen damit nur eine
    # laufende Postgres, keinen Migrationsstand (die CI prüft Migrationen separat
    # via `alembic upgrade head`).
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def db_session(engine: Engine) -> Generator[Session, None, None]:
    connection = engine.connect()
    transaction = connection.begin()
    # create_savepoint: commits im getesteten Code werden zu Savepoints und
    # landen trotzdem im Rollback der äusseren Transaktion.
    session = Session(bind=connection, join_transaction_mode="create_savepoint")
    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def client(db_session: Session) -> Generator[TestClient, None, None]:
    app.dependency_overrides[get_db] = lambda: db_session
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()
