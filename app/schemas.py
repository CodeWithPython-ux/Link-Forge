from typing import Optional

from pydantic import BaseModel, HttpUrl, Field


class URLCreate(BaseModel):

    original_url: HttpUrl
    custom_code: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=20
    )


class URLResponse(BaseModel):

    id: int
    original_url: str
    short_code: str
    clicks: int

    class Config:
        from_attributes = True