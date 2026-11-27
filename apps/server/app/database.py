from collections.abc import Generator

from app.config import get_settings
from sqlalchemy import text
from sqlalchemy.orm import Session
from wasteloop_db import create_database

engine, SessionLocal = create_database(get_settings().database_url)


def database_is_ready() -> bool:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return True


def get_db() -> Generator[Session, None, None]:
    with SessionLocal() as session:
        yield session
