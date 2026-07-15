"""
tests/unit/test_matrix_summary.py

Unit tests for MatrixSummary.
"""

from models.matrix_summary import MatrixSummary


# ---------------------------------------------------------------------


def test_empty() -> None:

    summary = MatrixSummary()

    assert summary.worked == 0
    assert summary.confirmed == 0
    assert summary.missing == 0
    assert summary.bands == 0
    assert summary.modes == 0


# ---------------------------------------------------------------------


def test_completion() -> None:

    summary = MatrixSummary(
        worked=100,
        confirmed=75,
    )

    assert summary.completion == 75.0


# ---------------------------------------------------------------------


def test_completion_empty() -> None:

    summary = MatrixSummary()

    assert summary.completion == 0.0
