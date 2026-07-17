"""
filters/year_filter.py

Year filter.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass

from filters.base_filter import BaseFilter
from models.adif_record import AdifRecord


@dataclass(
    frozen=True,
    slots=True,
)
class YearFilter(BaseFilter):
    """
    Filter records by QSO year.
    """

    year: int

    # ------------------------------------------------------------------

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record belongs to the specified year.
        """

        value = record.get("QSO_DATE")

        if not isinstance(value, str):
            return False

        if len(value) < 4:
            return False

        try:
            return int(value[:4]) == self.year
        except ValueError:
            return False
