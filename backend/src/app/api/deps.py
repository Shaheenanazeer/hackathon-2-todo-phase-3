from typing import Generator
from sqlmodel import Session, create_engine
from app.core.config import settings
from urllib.parse import urlparse
import logging

logger = logging.getLogger(__name__)

if not settings.DATABASE_URL:
    raise ValueError(
        "DATABASE_URL environment variable is required. "
        "Set it to your Neon PostgreSQL URL, e.g. postgresql://user:pass@host/neondb?sslmode=require"
    )

# Mask URL for logs (show only host and database name)
try:
    _parsed = urlparse(settings.DATABASE_URL)
    _db_log = f"{_parsed.hostname or 'localhost'}/{_parsed.path[1:].split('?')[0] or 'db'}"
except Exception:
    _db_log = "Neon PostgreSQL"

# PostgreSQL (Neon) engine; SSL is required by Neon (include ?sslmode=require in URL)
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    pool_pre_ping=True,
)

logger.info("Database engine created | connection=%s", _db_log)

def get_db() -> Generator:
    try:
        with Session(engine) as session:
            yield session
    except Exception as e:
        logger.error("Database session error: %s", e)
        raise
