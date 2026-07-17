"""
analysis/needed_analyzer.py

Needed DXCC analyzer.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from analysis.award_base import AwardBase
from analysis.dxcc_analyzer import DXCCAnalyzer


class NeededAnalyzer(AwardBase):
    """
    Analyze needed DXCC entities.
    """

    # ------------------------------------------------------------------

    def __init__(
        self,
        analyzer: DXCCAnalyzer,
    ) -> None:

        super().__init__(
            analyzer,
        )

    # ------------------------------------------------------------------

    def needed(self) -> list[int]:
        """
        Return needed DXCC entities.
        """

        return self.dxcc.missing()

    # ------------------------------------------------------------------

    @property
    def count(self) -> int:
        """
        Return number of needed DXCC entities.
        """

        return len(
            self.needed(),
        )
