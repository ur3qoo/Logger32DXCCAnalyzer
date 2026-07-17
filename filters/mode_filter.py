"""
filters/mode_filter.py

Mode filter.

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
class ModeFilter(BaseFilter):
    """
    Filter records by operating mode.
    """

    mode: str

    # ------------------------------------------------------------------

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record matches mode.
        """

        value = record.get("MODE")

        return isinstance(value, str) and value.upper() == self.mode.upper()
