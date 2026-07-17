"""
filters/not_filter.py

Logical NOT filter.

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
class NotFilter(BaseFilter):
    """
    Invert another filter.
    """

    operand: BaseFilter

    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return the inverse result of the wrapped filter.
        """

        return not self.operand(record)
