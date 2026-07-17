"""
filters/base_filter.py

Base class for all record filters.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from models.adif_record import AdifRecord


class BaseFilter(ABC):
    """
    Base class for all filters.
    """

    # ------------------------------------------------------------------

    @abstractmethod
    def match(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Return True if record matches filter.
        """

    # ------------------------------------------------------------------

    def __call__(
        self,
        record: AdifRecord,
    ) -> bool:
        """
        Make filter callable.
        """

        return self.match(record)
    # ------------------------------------------------------------------

    def __and__(
        self,
        other: BaseFilter,
    ) -> BaseFilter:
        """
        Combine two filters using logical AND.
        """

        from filters.and_filter import AndFilter

        return AndFilter(
            self,
            other,
        )

    # ------------------------------------------------------------------

    def __or__(
        self,
        other: BaseFilter,
    ) -> BaseFilter:
        """
        Combine two filters using logical OR.
        """
        from filters.or_filter import OrFilter
        return OrFilter(
            self,
            other,
        )

    # ------------------------------------------------------------------

    def __invert__(
        self,
    ) -> BaseFilter:
        """
        Invert filter.
        """
        from filters.not_filter import NotFilter
        return NotFilter(self)
