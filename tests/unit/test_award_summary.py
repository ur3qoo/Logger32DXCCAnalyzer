"""
tests/unit/test_award_summary.py

Unit tests for AwardSummary.
"""

from models.award_summary import AwardSummary

# ---------------------------------------------------------------------


def test_empty() -> None:

    summary = AwardSummary()

    assert summary.worked == 0
    assert summary.confirmed == 0
    assert summary.missing == 0
    assert summary.total == 0
    assert summary.remaining == 0
    assert summary.completion == 0.0


# ---------------------------------------------------------------------


def test_completion() -> None:

    summary = AwardSummary(
        total=340,
        confirmed=170,
    )

    assert summary.completion == 50.0


# ---------------------------------------------------------------------


def test_remaining() -> None:

    summary = AwardSummary(
        total=340,
        confirmed=250,
    )

    assert summary.remaining == 90
