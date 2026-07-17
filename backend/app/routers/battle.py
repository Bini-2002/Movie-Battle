from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.battle import BattlePair, BattlePickRequest, BattlePickResponse

router = APIRouter()


@router.get("/next", response_model=BattlePair)
async def get_next_battle(db: Session = Depends(get_db)) -> BattlePair:
    """
    Return two movies to pit against each other.
    Selection strategy: favour movies with fewer matches (Step 3).
    """
    # TODO (Step 3): select two movies, preferring lowest match_count
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Battle pair selection not yet implemented.",
    )


@router.post("/pick", response_model=BattlePickResponse)
async def pick_winner(payload: BattlePickRequest, db: Session = Depends(get_db)) -> BattlePickResponse:
    """
    Record the user's pick, update both movies' Elo ratings, and persist the comparison.
    """
    # TODO (Step 3): validate ids, call elo service, update DB, return result
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Battle pick not yet implemented.",
    )
