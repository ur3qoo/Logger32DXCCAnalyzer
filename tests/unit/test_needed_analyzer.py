"""
tests/unit/test_needed_analyzer.py

Unit tests for NeededAnalyzer.
"""

from analysis.dxcc_analyzer import DXCCAnalyzer
from analysis.needed_analyzer import NeededAnalyzer
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_empty() -> None:

    analyzer = NeededAnalyzer(
        DXCCAnalyzer(),
    )

    assert analyzer.count == 0

    assert analyzer.needed() == []


# ---------------------------------------------------------------------


def test_one_needed() -> None:

    dxcc = DXCCAnalyzer()

    record = AdifRecord()

    record["DXCC"] = "291"

    dxcc.add(
        record,
    )

    analyzer = NeededAnalyzer(
        dxcc,
    )

    assert analyzer.count == 1

    assert analyzer.needed() == [
        291,
    ]


# ---------------------------------------------------------------------


def test_confirmed_not_needed() -> None:

    dxcc = DXCCAnalyzer()

    record = AdifRecord()

    record["DXCC"] = "291"

    record["LOTW_QSL_RCVD"] = "Y"

    dxcc.add(
        record,
    )

    analyzer = NeededAnalyzer(
        dxcc,
    )

    assert analyzer.count == 0

    assert analyzer.needed() == []
