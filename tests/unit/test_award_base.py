"""
tests/unit/test_award_base.py

Unit tests for AwardBase.
"""

from analysis.award_base import AwardBase
from analysis.dxcc_analyzer import DXCCAnalyzer


class DummyAward(AwardBase):
    """
    Dummy implementation for testing.
    """

    pass


# ---------------------------------------------------------------------


def test_constructor() -> None:

    dxcc = DXCCAnalyzer()

    award = DummyAward(
        dxcc,
    )

    assert award.dxcc is dxcc


# ---------------------------------------------------------------------


def test_matrix() -> None:

    award = DummyAward(
        DXCCAnalyzer(),
    )

    assert award.matrix is not None


# ---------------------------------------------------------------------


def test_collection() -> None:

    award = DummyAward(
        DXCCAnalyzer(),
    )

    assert award.collection is not None


# ---------------------------------------------------------------------


def test_worked() -> None:

    award = DummyAward(
        DXCCAnalyzer(),
    )

    assert award.worked() == 0


# ---------------------------------------------------------------------


def test_confirmed() -> None:

    award = DummyAward(
        DXCCAnalyzer(),
    )

    assert award.confirmed() == 0


# ---------------------------------------------------------------------


def test_missing() -> None:

    award = DummyAward(
        DXCCAnalyzer(),
    )

    assert award.missing() == 0


# ---------------------------------------------------------------------


def test_len() -> None:

    award = DummyAward(
        DXCCAnalyzer(),
    )

    assert len(award) == 0


# ---------------------------------------------------------------------


def test_bool() -> None:

    award = DummyAward(
        DXCCAnalyzer(),
    )

    assert not award
