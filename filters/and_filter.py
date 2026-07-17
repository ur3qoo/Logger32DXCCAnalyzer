"""
filters/and_filter.py

Logical AND filter.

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
class AndFilter(BaseFilter):
    """
    Combine two filters using logical AND.
    """

    left: BaseFilter
    right: BaseFilter

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True only if both filters match.
        """

        return (
            self.left(record)
            and self.right(record)
        )
