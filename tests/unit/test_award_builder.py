"""
tests/unit/test_award_builder.py

Unit tests for AwardBuilder.
"""

from analysis.award_builder import AwardBuilder
from analysis.dxcc_analyzer import DXCCAnalyzer
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_empty() -> None:

    builder = AwardBuilder(
        DXCCAnalyzer(),
    )

    collection = builder.build()

    assert len(collection) == 0


# ---------------------------------------------------------------------


def test_one_entity() -> None:

    dxcc = DXCCAnalyzer()

    record = AdifRecord()

    record["DXCC"] = "291"
    record["CALL"] = "UR5QQ"
    record["BAND"] = "20M"
    record["MODE"] = "CW"

    dxcc.add(record)

    builder = AwardBuilder(
        dxcc,
    )

    collection = builder.build()

    assert len(collection) == 1

    status = collection.get("291")

    assert status is not None
    assert status.worked
    assert status.qso_count == 1
    assert status.bands == {"20M"}
    assert status.modes == {"CW"}


# ---------------------------------------------------------------------


def test_confirmed_entity() -> None:

    dxcc = DXCCAnalyzer()

    record = AdifRecord()

    record["DXCC"] = "291"
    record["LOTW_QSL_RCVD"] = "Y"

    dxcc.add(record)

    builder = AwardBuilder(
        dxcc,
    )

    collection = builder.build()

    status = collection.get("291")

    assert status is not None
    assert status.confirmed
    assert status.lotw
