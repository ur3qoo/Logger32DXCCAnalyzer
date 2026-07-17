"""
filters/itu_zone_filter.py

ITU Zone filter.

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
class ITUZoneFilter(BaseFilter):
    """
    Filter records by ITU zone.
    """

    zone: int

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record belongs to the specified ITU zone.
        """

        value = record.get("ITUZ")

        if value is None:
            return False

        try:
            return int(value) == self.zone
        except (TypeError, ValueError):
            return False
