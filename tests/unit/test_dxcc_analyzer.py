"""
tests/unit/test_dxcc_analyzer.py

Unit tests for DXCCAnalyzer.
"""

from analysis.dxcc_analyzer import DXCCAnalyzer
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def create_record(
    call: str,
    dxcc: str,
    *,
    band: str = "",
    mode: str = "",
) -> AdifRecord:
    """
    Create ADIF record for testing.
    """

    record = AdifRecord()

    record["CALL"] = call
    record["DXCC"] = dxcc

    if band:
        record["BAND"] = band

    if mode:
        record["MODE"] = mode

    return record


# ---------------------------------------------------------------------


def test_empty() -> None:

    analyzer = DXCCAnalyzer()

    assert analyzer.count == 0

    assert analyzer.worked() == []

    assert analyzer.confirmed() == []

    assert analyzer.missing() == []

    assert not analyzer


# ---------------------------------------------------------------------


def test_add_one_entity() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
        )
    )

    assert analyzer.count == 1

    assert analyzer.worked() == [288]

    assert analyzer.confirmed() == []

    assert analyzer.missing() == [288]


# ---------------------------------------------------------------------


def test_multiple_entities() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288"))

    analyzer.add(create_record("DL1ABC", "230"))

    analyzer.add(create_record("JA1XYZ", "339"))

    assert analyzer.count == 3

    assert analyzer.worked() == [
        230,
        288,
        339,
    ]

    assert analyzer.missing() == [
        230,
        288,
        339,
    ]


# ---------------------------------------------------------------------


def test_same_entity() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288"))

    analyzer.add(create_record("UT1ZZ", "288"))

    analyzer.add(create_record("UX0QQ", "288"))

    assert analyzer.count == 1

    assert analyzer.worked() == [288]


# ---------------------------------------------------------------------


def test_duplicate_qso() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288"))

    analyzer.add(create_record("UR5AA", "288"))

    assert analyzer.count == 1

    info = analyzer.entity(288)

    assert info is not None

    assert info.qso_count == 2

    assert info.calls == {"UR5AA"}


# ---------------------------------------------------------------------


def test_band_collection() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            band="20M",
        )
    )

    analyzer.add(
        create_record(
            "UT1ZZ",
            "288",
            band="40M",
        )
    )

    info = analyzer.entity(288)

    assert info is not None

    assert info.bands == {
        "20M",
        "40M",
    }


# ---------------------------------------------------------------------


def test_mode_collection() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            mode="CW",
        )
    )

    analyzer.add(
        create_record(
            "UT1ZZ",
            "288",
            mode="SSB",
        )
    )

    info = analyzer.entity(288)

    assert info is not None

    assert info.modes == {
        "CW",
        "SSB",
    }


# ---------------------------------------------------------------------


def test_invalid_dxcc() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "ABC"))

    assert analyzer.count == 0


# ---------------------------------------------------------------------


def test_missing_dxcc() -> None:

    analyzer = DXCCAnalyzer()

    record = AdifRecord()

    record["CALL"] = "UR5AA"

    analyzer.add(record)

    assert analyzer.count == 0


# ---------------------------------------------------------------------


def test_clear() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288"))

    analyzer.clear()

    assert analyzer.count == 0

    assert analyzer.worked() == []

    assert analyzer.confirmed() == []

    assert analyzer.missing() == []

    assert not analyzer


# ---------------------------------------------------------------------


def test_len() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288"))

    analyzer.add(create_record("DL1ABC", "230"))

    assert len(analyzer) == 2


# ---------------------------------------------------------------------


def test_bool() -> None:

    analyzer = DXCCAnalyzer()

    assert not analyzer

    analyzer.add(create_record("UR5AA", "288"))

    assert analyzer


# ---------------------------------------------------------------------


def test_entity() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288"))

    info = analyzer.entity(288)

    assert info is not None

    assert info.qso_count == 1

    assert info.calls == {"UR5AA"}


# ---------------------------------------------------------------------


def test_unknown_entity() -> None:

    analyzer = DXCCAnalyzer()

    assert analyzer.entity(288) is None
