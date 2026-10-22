from functools import lru_cache

from pymongo import ASCENDING, MongoClient
from pymongo.database import Database

from app.core.config import settings


@lru_cache
def get_mongo_client() -> MongoClient:
    return MongoClient(settings.mongodb_uri, serverSelectionTimeoutMS=3_000)


def get_database() -> Database:
    return get_mongo_client()[settings.mongodb_database]


def ensure_analysis_indexes(database: Database) -> None:
    """Create the expiry index before temporary analysis records are introduced."""
    database.analyses.create_index(
        [("expires_at", ASCENDING)],
        expireAfterSeconds=0,
        name="analysis_expiry",
    )


def database_is_available() -> bool:
    try:
        get_mongo_client().admin.command("ping")
    except Exception:
        return False
    return True

