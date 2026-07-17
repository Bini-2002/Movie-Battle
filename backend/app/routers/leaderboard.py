from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.movie import MovieResponse

router = APIRouter()


@router.get("/", response_model=List[MovieResponse])
async def get_leaderboard(
    limit: int = 50,
    db: Session = Depends(get_db),
) -> List[MovieResponse]:
    """
    Return movies sorted by Elo rating descending.
    Defaults to top 50.
    """
    # TODO (Step 6): query movies ordered by elo_rating DESC
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Leaderboard not yet implemented.",
    )
