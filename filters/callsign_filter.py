"""
filters/callsign_filter.py

Callsign filter.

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
class CallsignFilter(BaseFilter):
    """
    Filter records by callsign.
    """

    callsign: str

    # ------------------------------------------------------------------

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record matches callsign.
        """

        value = record.get("CALL")

        return (
            isinstance(value, str)
            and value.upper() == self.callsign.upper()
        )
