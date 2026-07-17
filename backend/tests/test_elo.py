"""
Unit tests for the Elo rating service.

These tests exercise pure math only — no DB, no FastAPI, no fixtures needed.
Every new Elo edge-case should live here before being wired to the DB.
"""

import pytest

from app.services.elo import expected_score, update_elo, INITIAL_RATING, DEFAULT_K


class TestExpectedScore:
    def test_equal_ratings_gives_fifty_percent(self) -> None:
        score = expected_score(1000.0, 1000.0)
        assert abs(score - 0.5) < 1e-9

    def test_higher_rated_has_higher_expectation(self) -> None:
        assert expected_score(1200.0, 1000.0) > 0.5

    def test_lower_rated_has_lower_expectation(self) -> None:
        assert expected_score(800.0, 1000.0) < 0.5

    def test_result_is_probability(self) -> None:
        score = expected_score(1500.0, 500.0)
        assert 0.0 <= score <= 1.0

    def test_symmetry(self) -> None:
        """expected_score(A, B) + expected_score(B, A) should equal 1."""
        a = expected_score(1200.0, 900.0)
        b = expected_score(900.0, 1200.0)
        assert abs(a + b - 1.0) < 1e-9


class TestUpdateElo:
    def test_winner_rating_increases(self) -> None:
        new_winner, _ = update_elo(1000.0, 1000.0)
        assert new_winner > 1000.0

    def test_loser_rating_decreases(self) -> None:
        _, new_loser = update_elo(1000.0, 1000.0)
        assert new_loser < 1000.0

    def test_rating_change_is_zero_sum(self) -> None:
        """Total Elo in the system should be conserved."""
        w, l = update_elo(1000.0, 1000.0)
        assert abs((w + l) - (1000.0 + 1000.0)) < 0.01

    def test_upset_gives_larger_gain(self) -> None:
        """Lower-rated winner should gain more than a higher-rated winner."""
        # Upset: 800 beats 1200
        w_upset, _ = update_elo(800.0, 1200.0)
        # Expected: 1200 beats 800
        w_expected, _ = update_elo(1200.0, 800.0)
        assert (w_upset - 800.0) > (w_expected - 1200.0)

    def test_initial_rating_equal_match(self) -> None:
        new_winner, new_loser = update_elo(INITIAL_RATING, INITIAL_RATING, k=DEFAULT_K)
        assert new_winner == INITIAL_RATING + DEFAULT_K / 2
        assert new_loser == INITIAL_RATING - DEFAULT_K / 2

    def test_custom_k_factor(self) -> None:
        w_high, _ = update_elo(1000.0, 1000.0, k=64)
        w_low, _ = update_elo(1000.0, 1000.0, k=16)
        assert w_high > w_low
