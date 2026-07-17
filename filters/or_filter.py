"""
filters/or_filter.py

Logical OR filter.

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
class OrFilter(BaseFilter):
    """
    Combine two filters using logical OR.
    """

    left: BaseFilter
    right: BaseFilter

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if either filter matches.
        """

        return (
            self.left(record)
            or self.right(record)
        )
