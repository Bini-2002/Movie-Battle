from datetime import datetime, UTC

from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship

from app.db.base import Base


class Comparison(Base):
    __tablename__ = "comparisons"

    id = Column(Integer, primary_key=True, index=True)
    movie_a_id = Column(Integer, ForeignKey("movies.id"), nullable=False)
    movie_b_id = Column(Integer, ForeignKey("movies.id"), nullable=False)
    winner_id = Column(Integer, ForeignKey("movies.id"), nullable=False)
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.now(UTC))

    movie_a = relationship("Movie", foreign_keys=[movie_a_id], back_populates="comparisons_as_a")
    movie_b = relationship("Movie", foreign_keys=[movie_b_id], back_populates="comparisons_as_b")
    winner = relationship("Movie", foreign_keys=[winner_id])
