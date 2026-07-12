"""
tests/unit/test_confirmation_analyzer.py

Unit tests for ConfirmationAnalyzer.
"""

from analysis.confirmation_analyzer import ConfirmationAnalyzer
from models.adif_record import AdifRecord
from models.dxcc_entity import DXCCEntity

# ---------------------------------------------------------------------


def create_record(**fields: str) -> AdifRecord:
    """
    Create ADIF record for testing.
    """

    record = AdifRecord()

    for name, value in fields.items():
        record[name] = value

    return record


# ---------------------------------------------------------------------


def test_empty_record() -> None:

    entity = DXCCEntity()

    record = create_record()

    ConfirmationAnalyzer.analyze(entity, record)

    assert not entity.confirmed

    assert not entity.lotw_confirmed

    assert not entity.eqsl_confirmed

    assert not entity.paper_confirmed


# ---------------------------------------------------------------------


def test_lotw_confirmation() -> None:

    entity = DXCCEntity()

    record = create_record(
        LOTW_QSL_RCVD="Y",
    )

    ConfirmationAnalyzer.analyze(entity, record)

    assert entity.confirmed

    assert entity.lotw_confirmed

    assert not entity.eqsl_confirmed

    assert not entity.paper_confirmed


# ---------------------------------------------------------------------


def test_eqsl_confirmation() -> None:

    entity = DXCCEntity()

    record = create_record(
        EQSL_QSL_RCVD="Y",
    )

    ConfirmationAnalyzer.analyze(entity, record)

    assert entity.confirmed

    assert not entity.lotw_confirmed

    assert entity.eqsl_confirmed

    assert not entity.paper_confirmed


# ---------------------------------------------------------------------


def test_paper_confirmation() -> None:

    entity = DXCCEntity()

    record = create_record(
        QSL_RCVD="Y",
    )

    ConfirmationAnalyzer.analyze(entity, record)

    assert entity.confirmed

    assert not entity.lotw_confirmed

    assert not entity.eqsl_confirmed

    assert entity.paper_confirmed


# ---------------------------------------------------------------------


def test_all_confirmations() -> None:

    entity = DXCCEntity()

    record = create_record(
        LOTW_QSL_RCVD="Y",
        EQSL_QSL_RCVD="Y",
        QSL_RCVD="Y",
    )

    ConfirmationAnalyzer.analyze(entity, record)

    assert entity.confirmed

    assert entity.lotw_confirmed

    assert entity.eqsl_confirmed

    assert entity.paper_confirmed


# ---------------------------------------------------------------------


def test_negative_values() -> None:

    entity = DXCCEntity()

    record = create_record(
        LOTW_QSL_RCVD="N",
        EQSL_QSL_RCVD="N",
        QSL_RCVD="N",
    )

    ConfirmationAnalyzer.analyze(entity, record)

    assert not entity.confirmed

    assert not entity.lotw_confirmed

    assert not entity.eqsl_confirmed

    assert not entity.paper_confirmed


# ---------------------------------------------------------------------


def test_lowercase_confirmation() -> None:

    entity = DXCCEntity()

    record = create_record(
        LOTW_QSL_RCVD="y",
    )

    ConfirmationAnalyzer.analyze(entity, record)

    assert entity.confirmed

    assert entity.lotw_confirmed


# ---------------------------------------------------------------------


def test_unknown_values() -> None:

    entity = DXCCEntity()

    record = create_record(
        LOTW_QSL_RCVD="?",
        EQSL_QSL_RCVD="R",
        QSL_RCVD="I",
    )

    ConfirmationAnalyzer.analyze(entity, record)

    assert not entity.confirmed


# ---------------------------------------------------------------------


def test_existing_confirmation_is_not_cleared() -> None:

    entity = DXCCEntity()

    entity.lotw_confirmed = True

    record = create_record()

    ConfirmationAnalyzer.analyze(entity, record)

    assert entity.lotw_confirmed

    assert entity.confirmed


# ---------------------------------------------------------------------


def test_partial_confirmation() -> None:

    entity = DXCCEntity()

    record = create_record(
        LOTW_QSL_RCVD="Y",
        EQSL_QSL_RCVD="N",
        QSL_RCVD="N",
    )

    ConfirmationAnalyzer.analyze(entity, record)

    assert entity.confirmed

    assert entity.lotw_confirmed

    assert not entity.eqsl_confirmed

    assert not entity.paper_confirmed
