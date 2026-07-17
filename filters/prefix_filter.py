"""
filters/prefix_filter.py

Prefix filter.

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
class PrefixFilter(BaseFilter):
    """
    Filter records by callsign prefix.
    """

    prefix: str

    # ------------------------------------------------------------------

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if callsign starts with prefix.
        """

        value = record.get("CALL")

        return (
            isinstance(value, str)
            and value.upper().startswith(
                self.prefix.upper(),
            )
        )

