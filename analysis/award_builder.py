"""
analysis/award_builder.py

Award collection builder.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from analysis.dxcc_analyzer import DXCCAnalyzer
from models.award_collection import AwardCollection
from models.award_status import AwardStatus


class AwardBuilder:
    """
    Build award collections from DXCC analyzer.
    """

    # ------------------------------------------------------------------

    def __init__(
        self,
        analyzer: DXCCAnalyzer,
    ) -> None:

        self._dxcc = analyzer

    # ------------------------------------------------------------------

    @property
    def dxcc(self) -> DXCCAnalyzer:
        """
        Return DXCC analyzer.
        """

        return self._dxcc

    # ------------------------------------------------------------------

    def build(self) -> AwardCollection:
        """
        Build award collection.
        """

        collection = AwardCollection()

        for entity in self._dxcc.entities():

            info = self._dxcc.entity(entity)

            if info is None:
                continue

            status = AwardStatus(
                entity=str(entity),
                worked=True,
                confirmed=info.confirmed,
                lotw=info.lotw_confirmed,
                eqsl=info.eqsl_confirmed,
                paper=info.paper_confirmed,
                qso_count=info.qso_count,
            )

            for band in info.bands:
                status.add_band(band)

            for mode in info.modes:
                status.add_mode(mode)

            collection.add(status)

        return collection
