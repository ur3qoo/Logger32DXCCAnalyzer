"""
models/award_collection.py

Collection of award status objects.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from collections.abc import Iterator

from models.award_status import AwardStatus
from models.award_summary import AwardSummary


class AwardCollection:
    """
    Collection of award status objects.
    """

    # ------------------------------------------------------------------

    def __init__(self) -> None:

        self._items: dict[str, AwardStatus] = {}

    # ------------------------------------------------------------------

    def add(
        self,
        status: AwardStatus,
    ) -> None:
        """
        Add one award status.
        """

        self._items[status.entity] = status

    # ------------------------------------------------------------------

    def get(
        self,
        entity: str,
    ) -> AwardStatus | None:
        """
        Return one award status.
        """

        return self._items.get(entity)

    # ------------------------------------------------------------------

    def values(self) -> list[AwardStatus]:
        """
        Return all award status objects.
        """

        return list(self._items.values())

    # ------------------------------------------------------------------

    def worked(self) -> list[AwardStatus]:
        """
        Return worked award entities.
        """

        return [item for item in self._items.values() if item.worked]

    # ------------------------------------------------------------------

    def confirmed(self) -> list[AwardStatus]:
        """
        Return confirmed award entities.
        """

        return [item for item in self._items.values() if item.confirmed]

    # ------------------------------------------------------------------

    def missing(self) -> list[AwardStatus]:
        """
        Return missing award entities.
        """

        return [item for item in self._items.values() if item.missing]

    # ------------------------------------------------------------------

    def entities(self) -> list[str]:
        """
        Return sorted entity identifiers.
        """

        return sorted(
            self._items,
        )

    # ------------------------------------------------------------------

    def contains(
        self,
        entity: str,
    ) -> bool:
        """
        Return True if entity exists.
        """

        return entity in self._items

    # ------------------------------------------------------------------

    def summary(self) -> AwardSummary:
        """
        Return collection summary.
        """

        worked = sum(1 for item in self._items.values() if item.worked)

        confirmed = sum(1 for item in self._items.values() if item.confirmed)

        missing = sum(1 for item in self._items.values() if item.missing)

        return AwardSummary(
            worked=worked,
            confirmed=confirmed,
            missing=missing,
            total=len(self._items),
        )

    # ------------------------------------------------------------------

    def __iter__(self) -> Iterator[AwardStatus]:

        return iter(
            self._items.values(),
        )

    # ------------------------------------------------------------------

    def __len__(self) -> int:

        return len(
            self._items,
        )

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:

        return bool(
            self._items,
        )
