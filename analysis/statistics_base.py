"""
analysis/statistics_base.py

Base class for DXCC statistics.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from analysis.dxcc_analyzer import DXCCAnalyzer

T = TypeVar("T")


class StatisticsBase(ABC, Generic[T]):
    """
    Base class for all statistics analyzers.
    """

    def __init__(
        self,
        analyzer: DXCCAnalyzer,
    ) -> None:

        self._analyzer = analyzer

    # ------------------------------------------------------------------

    @property
    def analyzer(self) -> DXCCAnalyzer:
        """
        Parent DXCC analyzer.
        """

        return self._analyzer

    # ------------------------------------------------------------------

    @abstractmethod
    def statistics(self) -> dict[str, T]:
        """
        Build statistics.
        """

    # ------------------------------------------------------------------

    def __len__(self) -> int:

        return len(self.statistics())

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:

        return bool(self.statistics())
