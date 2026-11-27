from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from app.config import get_settings

engine: Engine = create_engine(get_settings().database_url, pool_pre_ping=True)


def database_is_ready() -> bool:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return True
