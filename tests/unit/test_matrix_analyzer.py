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

    assert (
        matrix.cell(
            "20M",
            "CW",
        )
        is cell
    )


# ---------------------------------------------------------------------


def test_unknown_cell() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    assert (
        matrix.cell(
            "40M",
            "CW",
        )
        is None
    )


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


def test_bands() -> None:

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
        ),
    )

    matrix.add(
        BandMode(
            "20M",
            "FT8",
        ),
        MatrixCell(
            worked=True,
        ),
    )

    assert matrix.bands() == [
        "20M",
        "40M",
    ]

    # ---------------------------------------------------------------------


def test_modes() -> None:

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
        ),
    )

    matrix.add(
        BandMode(
            "15M",
            "FT8",
        ),
        MatrixCell(
            worked=True,
        ),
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

    assert matrix.modes() == [
        "CW",
        "FT8",
        "SSB",
    ]


# ---------------------------------------------------------------------


def test_worked_count() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode("20M", "CW"),
        MatrixCell(worked=True),
    )

    matrix.add(
        BandMode("40M", "SSB"),
        MatrixCell(worked=True),
    )

    matrix.add(
        BandMode("15M", "FT8"),
        MatrixCell(),
    )

    assert matrix.worked_count() == 2


# ---------------------------------------------------------------------


def test_confirmed_count() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode("20M", "CW"),
        MatrixCell(
            worked=True,
            confirmed=True,
        ),
    )

    matrix.add(
        BandMode("40M", "SSB"),
        MatrixCell(
            worked=True,
        ),
    )

    assert matrix.confirmed_count() == 1


# ---------------------------------------------------------------------


def test_missing_count() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode("20M", "CW"),
        MatrixCell(
            worked=True,
        ),
    )

    matrix.add(
        BandMode("40M", "SSB"),
        MatrixCell(
            worked=True,
            confirmed=True,
        ),
    )

    assert matrix.missing_count() == 1


# ---------------------------------------------------------------------


def test_summary() -> None:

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
            confirmed=True,
        ),
    )

    matrix.add(
        BandMode(
            "40M",
            "SSB",
        ),
        MatrixCell(
            worked=True,
        ),
    )

    summary = matrix.summary()

    assert summary.worked == 2
    assert summary.confirmed == 1
    assert summary.missing == 1
    assert summary.bands == 2
    assert summary.modes == 2


# ---------------------------------------------------------------------


def test_has_band() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode("20M", "CW"),
        MatrixCell(worked=True),
    )

    assert matrix.has_band("20M")
    assert not matrix.has_band("80M")


# ---------------------------------------------------------------------


def test_has_mode() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode("20M", "CW"),
        MatrixCell(worked=True),
    )

    assert matrix.has_mode("CW")
    assert not matrix.has_mode("FT8")


# ---------------------------------------------------------------------


def test_cell_count() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    matrix.add(
        BandMode("20M", "CW"),
        MatrixCell(worked=True),
    )

    matrix.add(
        BandMode("40M", "SSB"),
        MatrixCell(worked=True),
    )

    assert matrix.cell_count() == 2


# ---------------------------------------------------------------------


def test_is_empty() -> None:

    matrix = MatrixAnalyzer(
        DXCCAnalyzer(),
    )

    assert matrix.is_empty()

    matrix.add(
        BandMode("20M", "CW"),
        MatrixCell(worked=True),
    )

    assert not matrix.is_empty()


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
