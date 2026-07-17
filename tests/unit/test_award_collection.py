"""
tests/unit/test_award_collection.py

Unit tests for AwardCollection.
"""

from models.award_collection import AwardCollection
from models.award_status import AwardStatus

# ---------------------------------------------------------------------


def test_empty() -> None:

    collection = AwardCollection()

    assert len(collection) == 0
    assert not collection


# ---------------------------------------------------------------------


def test_add() -> None:

    collection = AwardCollection()

    collection.add(
        AwardStatus(
            entity="291",
        ),
    )

    assert len(collection) == 1


# ---------------------------------------------------------------------


def test_get() -> None:

    collection = AwardCollection()

    status = AwardStatus(
        entity="291",
    )

    collection.add(status)

    assert collection.get("291") is status


# ---------------------------------------------------------------------


def test_values() -> None:

    collection = AwardCollection()

    collection.add(
        AwardStatus(
            entity="291",
        ),
    )

    assert len(collection.values()) == 1


# ---------------------------------------------------------------------


def test_worked_confirmed_missing() -> None:

    collection = AwardCollection()

    collection.add(
        AwardStatus(
            entity="291",
            worked=True,
            confirmed=True,
        ),
    )

    collection.add(
        AwardStatus(
            entity="100",
            worked=True,
        ),
    )

    assert len(collection.worked()) == 2

    assert len(collection.confirmed()) == 1

    assert len(collection.missing()) == 1


# ---------------------------------------------------------------------


def test_entities() -> None:

    collection = AwardCollection()

    collection.add(
        AwardStatus(
            entity="291",
        ),
    )

    collection.add(
        AwardStatus(
            entity="100",
        ),
    )

    assert collection.entities() == [
        "100",
        "291",
    ]


# ---------------------------------------------------------------------


def test_contains() -> None:

    collection = AwardCollection()

    collection.add(
        AwardStatus(
            entity="291",
        ),
    )

    assert collection.contains("291")

    assert not collection.contains("100")


# ---------------------------------------------------------------------


def test_summary() -> None:

    collection = AwardCollection()

    collection.add(
        AwardStatus(
            entity="291",
            worked=True,
            confirmed=True,
        ),
    )

    collection.add(
        AwardStatus(
            entity="100",
            worked=True,
        ),
    )

    summary = collection.summary()

    assert summary.total == 2
    assert summary.worked == 2
    assert summary.confirmed == 1
    assert summary.missing == 1


# ---------------------------------------------------------------------


def test_iter() -> None:

    collection = AwardCollection()

    collection.add(
        AwardStatus(
            entity="291",
        ),
    )

    assert len(list(collection)) == 1
