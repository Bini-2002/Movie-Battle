from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.movie import MovieCreate, MovieResponse
from app.services import tmdb_client

router = APIRouter()


@router.get("/search", response_model=List[MovieResponse])
async def search_movies(query: str, db: Session = Depends(get_db)) -> List[MovieResponse]:
    """
    Search TMDB for movies matching `query`.
    Returns a list of MovieResponse objects (not yet saved to DB).
    """
    # TODO (Step 2): call tmdb_client.search() and map results
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TMDB search not yet implemented.",
    )


@router.post("/", response_model=MovieResponse, status_code=status.HTTP_201_CREATED)
async def add_movie(payload: MovieCreate, db: Session = Depends(get_db)) -> MovieResponse:
    """
    Add a movie to the local database by TMDB ID.
    Raises 409 if the movie already exists.
    """
    # TODO (Step 2): check for existing, fetch full TMDB details, insert
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Add movie not yet implemented.",
    )


@router.get("/", response_model=List[MovieResponse])
async def list_movies(db: Session = Depends(get_db)) -> List[MovieResponse]:
    """Return all movies currently in the database."""
    # TODO (Step 2): query db and return
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="List movies not yet implemented.",
    )
