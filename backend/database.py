from pymongo import MongoClient
from dotenv import load_dotenv
import os
import certifi  # ✅ ensure certifi is used

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("DB_NAME")

# ✅ Use TLS only for remote connections (MongoDB Atlas)
# For localhost, don't use TLS
if "localhost" in MONGO_URL or "127.0.0.1" in MONGO_URL:
    client = MongoClient(MONGO_URL)
else:
    # Use certifi for trusted TLS connection (for MongoDB Atlas)
    client = MongoClient(MONGO_URL, tls=True, tlsCAFile=certifi.where())

db = client[DB_NAME]

# Collections
users_collection = db["users"]
interviews_collection = db["interviews"]



