"""
tests/unit/test_matrix_cell.py

Unit tests for MatrixCell.
"""

from datetime import datetime

from models.matrix_cell import MatrixCell

# ---------------------------------------------------------------------


def test_empty_cell() -> None:

    cell = MatrixCell()

    assert not cell.worked
    assert not cell.confirmed
    assert not cell.lotw
    assert not cell.eqsl
    assert not cell.paper
    assert cell.last_qso is None


# ---------------------------------------------------------------------


def test_worked() -> None:

    cell = MatrixCell()

    cell.worked = True

    assert cell.worked


# ---------------------------------------------------------------------


def test_confirmed() -> None:

    cell = MatrixCell()

    cell.confirmed = True

    assert cell.confirmed


# ---------------------------------------------------------------------


def test_lotw() -> None:

    cell = MatrixCell()

    cell.lotw = True

    assert cell.lotw


# ---------------------------------------------------------------------


def test_eqsl() -> None:

    cell = MatrixCell()

    cell.eqsl = True

    assert cell.eqsl


# ---------------------------------------------------------------------


def test_paper() -> None:

    cell = MatrixCell()

    cell.paper = True

    assert cell.paper


# ---------------------------------------------------------------------


def test_last_qso() -> None:

    cell = MatrixCell()

    moment = datetime(
        2026,
        7,
        14,
        12,
        30,
    )

    cell.last_qso = moment

    assert cell.last_qso == moment


# ---------------------------------------------------------------------


def test_missing_false_when_not_worked() -> None:

    cell = MatrixCell()

    assert not cell.missing


# ---------------------------------------------------------------------


def test_missing_true() -> None:

    cell = MatrixCell()

    cell.worked = True

    assert cell.missing


# ---------------------------------------------------------------------


def test_missing_false_when_confirmed() -> None:

    cell = MatrixCell()

    cell.worked = True
    cell.confirmed = True

    assert not cell.missing


# ---------------------------------------------------------------------


def test_challenge_false() -> None:

    cell = MatrixCell()

    assert not cell.challenge


# ---------------------------------------------------------------------


def test_challenge_true() -> None:

    cell = MatrixCell()

    cell.confirmed = True

    assert cell.challenge


# ---------------------------------------------------------------------


def test_bool_false() -> None:

    cell = MatrixCell()

    assert not cell


# ---------------------------------------------------------------------


def test_bool_true() -> None:

    cell = MatrixCell()

    cell.worked = True

    assert cell


# ---------------------------------------------------------------------


def test_clear() -> None:

    cell = MatrixCell()

    cell.worked = True
    cell.confirmed = True
    cell.lotw = True
    cell.eqsl = True
    cell.paper = True
    cell.last_qso = datetime.now()

    cell.clear()

    assert not cell.worked
    assert not cell.confirmed
    assert not cell.lotw
    assert not cell.eqsl
    assert not cell.paper
    assert cell.last_qso is None


# ---------------------------------------------------------------------


def test_repr() -> None:

    cell = MatrixCell()

    assert "MatrixCell" in repr(cell)
