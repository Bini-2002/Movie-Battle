from pydantic import BaseModel

from app.schemas.movie import MovieResponse


class BattlePair(BaseModel):
    movie_a: MovieResponse
    movie_b: MovieResponse


class BattlePickRequest(BaseModel):
    movie_a_id: int
    movie_b_id: int
    winner_id: int


class BattlePickResponse(BaseModel):
    winner: MovieResponse
    loser: MovieResponse
    winner_new_elo: float
    loser_new_elo: float
