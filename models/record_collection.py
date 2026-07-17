"""
models/record_collection.py

Collection of ADIF records.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from collections.abc import Callable, Iterator

from models.adif_record import AdifRecord


class RecordCollection:
    """
    Collection of ADIF records.
    """

    # ------------------------------------------------------------------

    def __init__(self) -> None:

        self._records: list[AdifRecord] = []

    # ------------------------------------------------------------------

    def add(
        self,
        record: AdifRecord,
    ) -> None:
        """
        Add one ADIF record.
        """

        self._records.append(record)

    # ------------------------------------------------------------------

    def clear(self) -> None:
        """
        Remove all records.
        """

        self._records.clear()

    # ------------------------------------------------------------------

    def records(self) -> list[AdifRecord]:
        """
        Return copy of all records.
        """

        return list(self._records)

    # ------------------------------------------------------------------

    def filter(
        self,
        predicate: Callable[[AdifRecord], bool],
    ) -> RecordCollection:
        """
        Return filtered record collection.
        """

        result = RecordCollection()

        for record in self._records:

            if predicate(record):

                result.add(record)

        return result

    # ------------------------------------------------------------------

    def where(
        self,
        predicate: Callable[[AdifRecord], bool],
    ) -> RecordCollection:
        """
        Alias for filter().
        """

        return self.filter(predicate)

    # ------------------------------------------------------------------

    def count(self) -> int:
        """
        Return number of records.
        """

        return len(self._records)

    # ------------------------------------------------------------------

    def copy(self) -> RecordCollection:
        """
        Return shallow copy of collection.
        """

        result = RecordCollection()

        for record in self._records:

            result.add(record)

        return result

    # ------------------------------------------------------------------

    def first(self) -> AdifRecord | None:
        """
        Return first record.
        """

        if not self._records:
            return None

        return self._records[0]

    # ------------------------------------------------------------------

    def last(self) -> AdifRecord | None:
        """
        Return last record.
        """

        if not self._records:
            return None

        return self._records[-1]

    # ------------------------------------------------------------------

    def __getitem__(
        self,
        index: int,
    ) -> AdifRecord:

        return self._records[index]

    # ------------------------------------------------------------------

    def __iter__(self) -> Iterator[AdifRecord]:

        return iter(self._records)

    # ------------------------------------------------------------------

    def __len__(self) -> int:

        return len(self._records)

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:

        return bool(self._records)
