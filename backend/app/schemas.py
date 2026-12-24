"""API response schemas."""

from typing import Optional

from pydantic import BaseModel, ConfigDict


class BirdSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    thumbnail_url: Optional[str] = None


class BirdDetail(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    habitat: str
    diet: str
    fun_fact: str
    photo_url: Optional[str] = None
