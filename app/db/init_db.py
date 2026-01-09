from __future__ import annotations

from sqlalchemy import text
from app.db.database import engine, Base
from app.core.config import settings
from app.db import models  # noqa: F401

def init_db():
    if not settings.AUTO_MIGRATE:
        return

    # extensions
    with engine.begin() as conn:
        conn.execute(text('CREATE EXTENSION IF NOT EXISTS vector;'))
        conn.execute(text('CREATE EXTENSION IF NOT EXISTS "uuid-ossp";'))

    # tables
    Base.metadata.create_all(bind=engine)
