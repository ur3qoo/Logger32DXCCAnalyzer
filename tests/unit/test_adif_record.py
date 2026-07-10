"""
tests/unit/test_adif_record.py

Unit tests for AdifRecord.
"""

from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_set_and_get() -> None:

    record = AdifRecord()

    record["CALL"] = "UR9QQ"
    record["MODE"] = "CW"

    assert record["CALL"] == "UR9QQ"
    assert record["MODE"] == "CW"


# ---------------------------------------------------------------------


def test_get_default() -> None:

    record = AdifRecord()

    assert record.get("CALL") is None


# ---------------------------------------------------------------------


def test_contains() -> None:

    record = AdifRecord()

    record["CALL"] = "UR9QQ"

    assert "CALL" in record
    assert "MODE" not in record


# ---------------------------------------------------------------------


def test_len() -> None:

    record = AdifRecord()

    assert len(record) == 0

    record["CALL"] = "UR9QQ"

    assert len(record) == 1


# ---------------------------------------------------------------------


def test_bool() -> None:

    record = AdifRecord()

    assert not record

    record["CALL"] = "UR9QQ"

    assert record


# ---------------------------------------------------------------------


def test_to_adif() -> None:

    record = AdifRecord()

    record["CALL"] = "UR9QQ"
    record["MODE"] = "CW"
    record["DXCC"] = "288"

    assert record.to_adif() == "<CALL:5>UR9QQ" "<MODE:2>CW" "<DXCC:3>288" "<EOR>"
