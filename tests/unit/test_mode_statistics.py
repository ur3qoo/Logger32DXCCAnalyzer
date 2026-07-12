"""
tests/unit/test_mode_statistics.py

Unit tests for ModeStatistics.
"""

from analysis.dxcc_analyzer import DXCCAnalyzer
from analysis.mode_statistics import ModeStatistics
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def create_record(
    call: str,
    dxcc: str,
    mode: str,
    *,
    confirmed: bool = False,
) -> AdifRecord:
    """
    Create ADIF record for testing.
    """

    record = AdifRecord()

    record["CALL"] = call
    record["DXCC"] = dxcc
    record["MODE"] = mode

    if confirmed:
        record["LOTW_QSL_RCVD"] = "Y"

    return record


# ---------------------------------------------------------------------


def test_empty_statistics() -> None:

    analyzer = DXCCAnalyzer()

    statistics = ModeStatistics(analyzer)

    assert statistics.statistics() == {}

    assert statistics.modes() == []

    assert len(statistics) == 0

    assert not statistics


# ---------------------------------------------------------------------


def test_single_mode() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            "CW",
        )
    )

    statistics = ModeStatistics(analyzer)

    info = statistics.mode("CW")

    assert info is not None

    assert info.mode == "CW"

    assert info.worked == 1

    assert info.confirmed == 0

    assert info.missing == 1


# ---------------------------------------------------------------------


def test_confirmed_mode() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            "CW",
            confirmed=True,
        )
    )

    statistics = ModeStatistics(analyzer)

    info = statistics.mode("CW")

    assert info is not None

    assert info.worked == 1

    assert info.confirmed == 1

    assert info.missing == 0

    assert info.lotw == 1


# ---------------------------------------------------------------------


def test_multiple_modes() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "CW"))

    analyzer.add(create_record("UT1ZZ", "291", "SSB"))

    analyzer.add(create_record("UX0XX", "054", "CW"))

    statistics = ModeStatistics(analyzer)

    assert statistics.worked("CW") == 2

    assert statistics.worked("SSB") == 1

    assert statistics.worked("FT8") == 0


# ---------------------------------------------------------------------


def test_mode_list() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "SSB"))

    analyzer.add(create_record("UT1ZZ", "291", "CW"))

    analyzer.add(create_record("UX0XX", "054", "FT8"))

    statistics = ModeStatistics(analyzer)

    assert statistics.modes() == [
        "CW",
        "FT8",
        "SSB",
    ]


# ---------------------------------------------------------------------


def test_contains() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "CW"))

    statistics = ModeStatistics(analyzer)

    assert statistics.contains("CW")

    assert not statistics.contains("RTTY")


# ---------------------------------------------------------------------


def test_completion() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            "CW",
            confirmed=True,
        )
    )

    analyzer.add(
        create_record(
            "UT1ZZ",
            "291",
            "CW",
        )
    )

    statistics = ModeStatistics(analyzer)

    info = statistics.mode("CW")

    assert info is not None

    assert info.worked == 2

    assert info.confirmed == 1

    assert info.missing == 1

    assert info.completion == 50.0


# ---------------------------------------------------------------------


def test_unknown_mode() -> None:

    analyzer = DXCCAnalyzer()

    statistics = ModeStatistics(analyzer)

    assert statistics.mode("RTTY") is None

    assert statistics.worked("RTTY") == 0

    assert statistics.confirmed("RTTY") == 0

    assert statistics.missing("RTTY") == 0


# ---------------------------------------------------------------------


def test_case_insensitive_lookup() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "CW"))

    statistics = ModeStatistics(analyzer)

    assert statistics.worked("cw") == 1

    assert statistics.contains("cw")

    assert statistics.mode("cw") is not None
