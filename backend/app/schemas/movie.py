from datetime import datetime
from typing import Optional

from pydantic import BaseModel, computed_field


TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"


class MovieBase(BaseModel):
    tmdb_id: int
    title: str
    overview: Optional[str] = None
    poster_path: Optional[str] = None
    release_year: Optional[int] = None


class MovieCreate(MovieBase):
    pass


class MovieResponse(MovieBase):
    id: int
    elo_rating: float
    match_count: int
    created_at: datetime

    @computed_field  # type: ignore[misc]
    @property
    def poster_url(self) -> Optional[str]:
        if self.poster_path:
            return f"{TMDB_IMAGE_BASE}{self.poster_path}"
        return None

    model_config = {"from_attributes": True}
