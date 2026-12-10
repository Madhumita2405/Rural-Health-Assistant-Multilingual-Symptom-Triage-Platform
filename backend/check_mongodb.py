
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

uri = os.getenv("MONGODB_URI", "").strip()

if not uri:
    raise SystemExit("ERROR: MONGODB_URI is missing from .env")

try:
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)

    # Actually contact the MongoDB server.
    client.admin.command("ping")
    print("SUCCESS: Connected to MongoDB!")

    # Use the database name configured for your project.
    db = client["sehat_ai"]
    result = db["connection_test"].insert_one({
        "message": "MongoDB connection test",
        "status": "success"
    })

    print("Inserted document ID:", result.inserted_id)
    print("Saved successfully:", result.acknowledged)
    print("Database:", db.name)
    print("Collections:", db.list_collection_names())

except Exception as exc:
    print("ERROR: Could not connect to MongoDB.")
    print("Error type:", type(exc).__name__)

finally:
    if "client" in locals():
        client.close()
