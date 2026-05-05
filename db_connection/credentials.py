from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

def get_db():
    connection_string = os.environ.get("MONGODB_URI")
    if not connection_string:
        raise ValueError("MONGODB_URI environment variable not set")

    client = MongoClient(connection_string)
    db = client.trading

    collection_names = db.list_collection_names()
    print("Collections in the database:", collection_names)

    return db
