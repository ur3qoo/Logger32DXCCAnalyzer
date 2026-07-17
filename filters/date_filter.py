"""
filters/date_filter.py

Date range filter.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from filters.base_filter import BaseFilter
from models.adif_record import AdifRecord


@dataclass(
    frozen=True,
    slots=True,
)
class DateFilter(BaseFilter):
    """
    Filter records by QSO date range.
    """

    start: date | None = None
    end: date | None = None

    # ------------------------------------------------------------------

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record date is inside the range.
        """

        value = record.get("QSO_DATE")

        if not isinstance(value, str):
            return False

        try:
            qso_date = datetime.strptime(
                value,
                "%Y%m%d",
            ).date()
        except ValueError:
            return False

        if self.start is not None and qso_date < self.start:
            return False

        if self.end is not None and qso_date > self.end:
            return False

        return True
