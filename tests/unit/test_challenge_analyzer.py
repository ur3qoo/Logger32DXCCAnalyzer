"""
tests/unit/test_challenge_analyzer.py

Unit tests for ChallengeAnalyzer.
"""

from analysis.challenge_analyzer import ChallengeAnalyzer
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
    Create ADIF record.
    """

    record = AdifRecord()

    record["CALL"] = call
    record["DXCC"] = dxcc
    record["BAND"] = band

    if confirmed:
        record["LOTW_QSL_RCVD"] = "Y"

    return record


# ---------------------------------------------------------------------


def test_empty_challenge() -> None:

    analyzer = DXCCAnalyzer()

    challenge = ChallengeAnalyzer(analyzer)

    assert challenge.score == 0

    assert challenge.statistics() == {}

    assert challenge.bands() == []

    assert len(challenge) == 0

    assert not challenge


# ---------------------------------------------------------------------


def test_single_confirmed_band() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            "20M",
            confirmed=True,
        )
    )

    challenge = ChallengeAnalyzer(analyzer)

    info = challenge.band("20M")

    assert info is not None

    assert info.band == "20M"

    assert info.worked == 1

    assert info.confirmed == 1

    assert info.missing == 0

    assert challenge.score == 1


# ---------------------------------------------------------------------


def test_single_unconfirmed_band() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(
        create_record(
            "UR5AA",
            "288",
            "20M",
        )
    )

    challenge = ChallengeAnalyzer(analyzer)

    info = challenge.band("20M")

    assert info is not None

    assert info.worked == 1

    assert info.confirmed == 0

    assert info.missing == 1

    assert challenge.score == 0


# ---------------------------------------------------------------------


def test_multiple_bands() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "20M", confirmed=True))

    analyzer.add(create_record("UT1ZZ", "291", "40M", confirmed=True))

    analyzer.add(create_record("UX0XX", "054", "15M"))

    challenge = ChallengeAnalyzer(analyzer)

    assert challenge.score == 2

    assert challenge.band("20M") is not None

    assert challenge.band("40M") is not None

    assert challenge.band("15M") is not None


# ---------------------------------------------------------------------


def test_band_list() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "40M"))

    analyzer.add(create_record("UT1ZZ", "291", "20M"))

    analyzer.add(create_record("UX0XX", "054", "15M"))

    challenge = ChallengeAnalyzer(analyzer)

    assert challenge.bands() == [
        "15M",
        "20M",
        "40M",
    ]


# ---------------------------------------------------------------------


def test_unknown_band() -> None:

    analyzer = DXCCAnalyzer()

    challenge = ChallengeAnalyzer(analyzer)

    assert challenge.band("160M") is None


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

    challenge = ChallengeAnalyzer(analyzer)

    info = challenge.band("20M")

    assert info is not None

    assert info.worked == 2

    assert info.confirmed == 1

    assert info.missing == 1

    assert info.completion == 50.0


# ---------------------------------------------------------------------


def test_duplicate_qso_same_band() -> None:

    analyzer = DXCCAnalyzer()

    analyzer.add(create_record("UR5AA", "288", "20M"))

    analyzer.add(create_record("UR5BB", "288", "20M"))

    challenge = ChallengeAnalyzer(analyzer)

    info = challenge.band("20M")

    assert info is not None

    #
    # One DXCC on one band
    #

    assert info.worked == 1

    assert challenge.score == 0


# ---------------------------------------------------------------------


def test_same_dxcc_different_bands() -> None:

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
            "UR5AA",
            "288",
            "40M",
            confirmed=True,
        )
    )

    challenge = ChallengeAnalyzer(analyzer)

    assert challenge.score == 2

    assert challenge.band("20M") is not None

    assert challenge.band("40M") is not None
