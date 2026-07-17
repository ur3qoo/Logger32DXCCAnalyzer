"""
filters/dxcc_filter.py

DXCC filter.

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
class DXCCFilter(BaseFilter):
    """
    Filter records by DXCC entity.
    """

    dxcc: int

    # ------------------------------------------------------------------

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record belongs to the specified DXCC entity.
        """

        value = record.get("DXCC")

        if value is None:
            return False

        try:
            return int(value) == self.dxcc
        except (TypeError, ValueError):
            return False
