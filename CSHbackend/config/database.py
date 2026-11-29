"""MongoDB connection and collection configuration."""

import os

from pymongo import MongoClient

mongodb_uri = os.getenv("MONGODB_URI")
if not mongodb_uri:
    raise RuntimeError("MONGODB_URI environment variable is not set")

client = MongoClient(mongodb_uri)

db = client.community_story_hub

stories_collection = db["stories"]
users_collection = db["users"]
