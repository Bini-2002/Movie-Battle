"""
Elo rating service — pure math, no DB or FastAPI dependencies.

Standard Elo formula:
    E_a = 1 / (1 + 10 ^ ((R_b - R_a) / 400))
    R_a' = R_a + K * (S_a - E_a)

where:
    R_a, R_b  = current ratings
    E_a       = expected score for player A
    S_a       = actual score (1 = win, 0 = loss)
    K         = K-factor (sensitivity of rating change)
"""

DEFAULT_K = 32
INITIAL_RATING = 1000.0


def expected_score(rating_a: float, rating_b: float) -> float:
    """
    Return the expected score (probability of winning) for player A
    given ratings for A and B.

    Result is a float in [0, 1].
    """
    return 1.0 / (1.0 + 10 ** ((rating_b - rating_a) / 400.0))


def update_elo(
    winner_rating: float,
    loser_rating: float,
    k: float = DEFAULT_K,
) -> tuple[float, float]:
    """
    Calculate new Elo ratings after a match where `winner` beat `loser`.

    Returns:
        (new_winner_rating, new_loser_rating)
    """
    expected_winner = expected_score(winner_rating, loser_rating)
    expected_loser = expected_score(loser_rating, winner_rating)

    new_winner = winner_rating + k * (1.0 - expected_winner)
    new_loser = loser_rating + k * (0.0 - expected_loser)

    return round(new_winner, 2), round(new_loser, 2)
