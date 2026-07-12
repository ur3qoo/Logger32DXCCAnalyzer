"""
tests/unit/test_band_statistics.py

Unit tests for BandStatistics.
"""

from analysis.band_statistics import BandStatistics
from analysis.dxcc_analyzer import DXCCAnalyzer
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def create_record(
    call: str,
    dxcc: str,
    band: str,
    *,
    confirmed: bool = False,
) -> AdifRecord:
    """
    Create ADIF record for testing.
    """

    record = AdifRecord()

    record["CALL"] = call
    record["DXCC"] = dxcc
    record["BAND"] = band

    if confirmed:
        record["LOTW_QSL_RCVD"] = "Y"

    return record


# ---------------------------------------------------------------------


def test_empty_statistics() -> None:

    analyzer = DXCCAnalyzer()

    statistics = BandStatistics(analyzer)

    assert statistics.statistics() == {}

    assert statistics.bands() == []

    assert len(statistics) == 0

    assert not statistics


# ---------------------------------------------------------------------


def test_single_band() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            "20M",
        )
    )

    statistics = BandStatistics(analyzer)

    info = statistics.band("20M")

    assert info is not None

    assert info.band == "20M"

    assert info.worked == 1

    assert info.confirmed == 0

    assert info.missing == 1


# ---------------------------------------------------------------------


def test_confirmed_band() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            "20M",
            confirmed=True,
        )
    )

    statistics = BandStatistics(analyzer)

    info = statistics.band("20M")

    assert info is not None

    assert info.worked == 1

    assert info.confirmed == 1

    assert info.missing == 0

    assert info.lotw == 1


# ---------------------------------------------------------------------


def test_multiple_bands() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "20M"))

    analyzer.add(create_record("UT1ZZ", "291", "40M"))

    analyzer.add(create_record("UX0XX", "054", "20M"))

    statistics = BandStatistics(analyzer)

    assert statistics.worked("20M") == 2

    assert statistics.worked("40M") == 1

    assert statistics.worked("80M") == 0


# ---------------------------------------------------------------------


def test_band_list() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "40M"))

    analyzer.add(create_record("UT1ZZ", "291", "20M"))

    analyzer.add(create_record("UX0XX", "054", "15M"))

    statistics = BandStatistics(analyzer)

    assert statistics.bands() == [
        "15M",
        "20M",
        "40M",
    ]


# ---------------------------------------------------------------------


def test_contains() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "20M"))

    statistics = BandStatistics(analyzer)

    assert statistics.contains("20M")

    assert not statistics.contains("80M")


# ---------------------------------------------------------------------


def test_completion() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            "20M",
            confirmed=True,
        )
    )

    analyzer.add(
        create_record(
            "UT1ZZ",
            "291",
            "20M",
        )
    )

    statistics = BandStatistics(analyzer)

    info = statistics.band("20M")

    assert info is not None

    assert info.worked == 2

    assert info.confirmed == 1

    assert info.missing == 1

    assert info.completion == 50.0


# ---------------------------------------------------------------------


def test_unknown_band() -> None:

    analyzer = DXCCAnalyzer()

    statistics = BandStatistics(analyzer)

    assert statistics.band("160M") is None

    assert statistics.worked("160M") == 0

    assert statistics.confirmed("160M") == 0

    assert statistics.missing("160M") == 0
