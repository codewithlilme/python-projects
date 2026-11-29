#Validating story data at the API boundary

from pydantic import BaseModel,Field

from typing import Optional


from datetime import datetime, timezone


class Story(BaseModel):
    title: str
    text: str
    author_id: str
    summary: Optional[str] = None
    image_url: Optional[str] = None
    created_at:  datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc))