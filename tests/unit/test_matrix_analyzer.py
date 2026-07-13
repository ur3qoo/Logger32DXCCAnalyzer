"""
tests/unit/test_matrix_analyzer.py

Unit tests for MatrixAnalyzer.
"""

from analysis.dxcc_analyzer import DXCCAnalyzer
from analysis.matrix_analyzer import MatrixAnalyzer
from models.band_mode import BandMode
from models.matrix_cell import MatrixCell

# ---------------------------------------------------------------------


def test_empty_matrix() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    assert len(matrix) == 0

    assert not matrix


# ---------------------------------------------------------------------


def test_add_cell() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    band_mode = BandMode(
        "20M",
        "CW",
    )

    cell = MatrixCell(
        worked=True,
    )

    matrix.add(
        band_mode,
        cell,
    )

    assert len(matrix) == 1

    assert matrix


# ---------------------------------------------------------------------


def test_cell() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    band_mode = BandMode(
        "20M",
        "CW",
    )

    cell = MatrixCell(
        worked=True,
    )

    matrix.add(
        band_mode,
        cell,
    )

    assert matrix.cell(
        "20M",
        "CW",
    ) is cell


# ---------------------------------------------------------------------


def test_unknown_cell() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    assert matrix.cell(
        "40M",
        "CW",
    ) is None


# ---------------------------------------------------------------------


def test_worked() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode(
            "20M",
            "CW",
        ),
        MatrixCell(
            worked=True,
        ),
    )

    matrix.add(
        BandMode(
            "40M",
            "SSB",
        ),
        MatrixCell(),
    )

    worked = matrix.worked()

    assert worked == [
        BandMode(
            "20M",
            "CW",
        ),
    ]


# ---------------------------------------------------------------------


def test_missing() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode(
            "20M",
            "CW",
        ),
        MatrixCell(
            worked=True,
        ),
    )

    matrix.add(
        BandMode(
            "40M",
            "SSB",
        ),
        MatrixCell(
            worked=True,
            confirmed=True,
        ),
    )

    missing = matrix.missing()

    assert missing == [
        BandMode(
            "20M",
            "CW",
        ),
    ]


# ---------------------------------------------------------------------


def test_clear() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode(
            "20M",
            "CW",
        ),
        MatrixCell(
            worked=True,
        ),
    )

    matrix.clear()

    assert len(matrix) == 0

    assert not matrix


# ---------------------------------------------------------------------


def test_matrix_property_returns_copy() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode(
            "20M",
            "CW",
        ),
        MatrixCell(
            worked=True,
        ),
    )

    copy = matrix.matrix

    copy.clear()

    assert len(copy) == 0

    assert len(matrix) == 1


# ---------------------------------------------------------------------


def test_dxcc_property() -> None:

    analyzer = DXCCAnalyzer()

    matrix = MatrixAnalyzer(
        analyzer,
    )

    assert matrix.dxcc is analyzer
