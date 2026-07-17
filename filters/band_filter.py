"""
filters/band_filter.py

Band filter.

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
class BandFilter(BaseFilter):
    """
    Filter records by amateur radio band.
    """

    band: str

    # ------------------------------------------------------------------

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record matches band.
        """

        value = record.get("BAND")

        return isinstance(value, str) and value.upper() == self.band.upper()
