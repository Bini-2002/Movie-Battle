from datetime import datetime, UTC

from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship

from app.db.base import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    tmdb_id = Column(Integer, unique=True, nullable=False, index=True)
    title = Column(String, nullable=False)
    overview = Column(String, nullable=True)
    poster_path = Column(String, nullable=True)  # relative TMDB path, e.g. "/abc123.jpg"
    release_year = Column(Integer, nullable=True)
    elo_rating = Column(Float, nullable=False, default=1000.0)
    match_count = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.now(UTC))

    # Relationships to comparisons where this movie was a participant
    comparisons_as_a = relationship(
        "Comparison",
        foreign_keys="Comparison.movie_a_id",
        back_populates="movie_a",
    )
    comparisons_as_b = relationship(
        "Comparison",
        foreign_keys="Comparison.movie_b_id",
        back_populates="movie_b",
    )
