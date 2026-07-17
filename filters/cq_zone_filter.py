"""
filters/cq_zone_filter.py

CQ Zone filter.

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
class CQZoneFilter(BaseFilter):
    """
    Filter records by CQ zone.
    """

    zone: int

    # ------------------------------------------------------------------

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record belongs to the specified CQ zone.
        """

        value = record.get("CQZ")

        if value is None:
            return False

        try:
            return int(value) == self.zone
        except (TypeError, ValueError):
            return False

