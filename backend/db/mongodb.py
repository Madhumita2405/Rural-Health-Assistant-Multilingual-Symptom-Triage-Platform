"""
Rural Health Assistant - MongoDB Database Connector (Optional)
Connects to MongoDB via PyMongo if MONGODB_URI is provided.
Gracefully falls back to local in-memory storage if MongoDB is not configured or unavailable.
Updates existing topics and purges obsolete pregnancy/breastfeeding topics on initialization.
"""

import os
import logging
from typing import List, Optional, Dict, Any
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger("rural_health_assistant.db")

_client = None
_db = None
_is_connected = False

def init_db():
    """Attempts to connect to MongoDB, seeds or updates health topics, and removes obsolete entries."""
    global _client, _db, _is_connected

    load_dotenv(override=False)
    mongodb_uri = os.getenv("MONGODB_URI", "").strip()
    mongodb_database = os.getenv("MONGODB_DATABASE", "rural_health_assistant").strip()
    if not mongodb_uri:
        if _client is not None:
            _client.close()
        _client = None
        _db = None
        logger.info("No MONGODB_URI configured. Running in Local Demo Mode with in-memory health topics.")
        _is_connected = False
        return

    try:
        from pymongo import MongoClient, UpdateOne
        from data.health_topics import HEALTH_TOPICS

        _client = MongoClient(
            mongodb_uri,
            connectTimeoutMS=1000,
            serverSelectionTimeoutMS=1500,
            socketTimeoutMS=3000,
        )
        # Test connection
        _client.admin.command('ping')
        _db = _client[mongodb_database]
        _is_connected = True
        logger.info("Successfully connected to configured MongoDB database.")

        topics_collection = _db["health_topics"]

        # Remove obsolete pregnancy or breastfeeding entries if previously inserted
        obsolete_filter = {
            "$or": [
                {"id": "maternal-nutrition"},
                {"id": {"$regex": "pregnant|breastfeed|maternal|lactat", "$options": "i"}},
                {"title": {"$regex": "pregnant|breastfeed|maternal|lactat", "$options": "i"}}
            ]
        }
        deleted_result = topics_collection.delete_many(obsolete_filter)
        if deleted_result.deleted_count > 0:
            logger.info(f"Removed {deleted_result.deleted_count} obsolete topic entries from MongoDB.")

        # Upsert clean health topics
        operations = [
            UpdateOne({"id": t["id"]}, {"$set": dict(t)}, upsert=True)
            for t in HEALTH_TOPICS
        ]
        if operations:
            topics_collection.bulk_write(operations)
            logger.info("Health topics synchronized successfully in MongoDB.")

    except Exception as e:
        if _client is not None:
            _client.close()
        _client = None
        _db = None
        logger.warning("MongoDB initialization failed (%s). Falling back to local topic data.", type(e).__name__)
        _is_connected = False

def is_db_connected() -> bool:
    """Returns True if live MongoDB connection is active."""
    return _is_connected


def close_db():
    """Close the optional MongoDB client during application shutdown."""
    global _client, _db, _is_connected
    if _client is not None:
        _client.close()
    _client = None
    _db = None
    _is_connected = False

def get_topics_from_db() -> Optional[List[Dict[str, Any]]]:
    """Retrieves topics from MongoDB if connected."""
    if not _is_connected or _db is None:
        return None
    try:
        topics_col = _db["health_topics"]
        items = list(topics_col.find({}, {"_id": 0}))
        return items if items else None
    except Exception as e:
        logger.error("Error reading topics from MongoDB (%s).", type(e).__name__)
        return None

def get_topic_by_id_from_db(topic_id: str) -> Optional[Dict[str, Any]]:
    """Retrieves single topic from MongoDB by id."""
    if not _is_connected or _db is None:
        return None
    try:
        topics_col = _db["health_topics"]
        item = topics_col.find_one({"id": topic_id}, {"_id": 0})
        return item
    except Exception as e:
        logger.error("Error reading a topic from MongoDB (%s).", type(e).__name__)
        return None
