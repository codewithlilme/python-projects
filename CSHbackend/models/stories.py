#perform operations on stories data ie:CRUD

from config.database import stories_collection

def create_story(story_data: dict) -> str:
    result = stories_collection.insert_one(story_data)
    return str(result.inserted_id)