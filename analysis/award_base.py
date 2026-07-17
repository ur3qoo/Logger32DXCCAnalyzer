"""
analysis/award_base.py

Base class for award analyzers.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from analysis.award_builder import AwardBuilder
from analysis.dxcc_analyzer import DXCCAnalyzer
from analysis.matrix_analyzer import MatrixAnalyzer
from models.award_collection import AwardCollection


class AwardBase:
    """
    Base class for all award analyzers.
    """

    # ------------------------------------------------------------------

    def __init__(
        self,
        analyzer: DXCCAnalyzer,
    ) -> None:

        self._dxcc = analyzer

        self._matrix = MatrixAnalyzer(
            analyzer,
        )
        self._collection = AwardBuilder(
            analyzer,
        ).build()

    # ------------------------------------------------------------------

    @property
    def dxcc(self) -> DXCCAnalyzer:
        """
        Return DXCC analyzer.
        """

        return self._dxcc

    # ------------------------------------------------------------------

    @property
    def matrix(self) -> MatrixAnalyzer:
        """
        Return matrix analyzer.
        """

        return self._matrix

    # ------------------------------------------------------------------

    @property
    def collection(self) -> AwardCollection:
        """
        Return award collection.
        """

        return self._collection

    # ------------------------------------------------------------------

    def worked(self) -> int:
        """
        Return worked entities.
        """

        return len(
            self.collection.worked(),
        )

    # ------------------------------------------------------------------

    def confirmed(self) -> int:
        """
        Return confirmed entities.
        """

        return len(
            self.collection.confirmed(),
        )

    # ------------------------------------------------------------------

    def missing(self) -> int:
        """
        Return missing entities.
        """

        return len(
            self.collection.missing(),
        )

    # ------------------------------------------------------------------

    def __len__(self) -> int:

        return self.worked()

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:

        return bool(
            self._dxcc,
        )
