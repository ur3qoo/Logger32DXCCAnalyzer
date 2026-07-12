"""
analysis/band_statistics.py

Band statistics.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from analysis.statistics_base import StatisticsBase
from models.band_info import BandInfo


class BandStatistics(StatisticsBase[BandInfo]):
    """
    Statistics grouped by amateur radio bands.
    """

    # ------------------------------------------------------------------

    def statistics(self) -> dict[str, BandInfo]:
        """
        Build statistics for every amateur radio band.
        """

        result: dict[str, BandInfo] = {}

        for entity in self.analyzer.entities_iter():

            for band in entity.bands:

                info = result.setdefault(
                    band,
                    BandInfo(band=band),
                )

                info.worked += 1

                if entity.confirmed:
                    info.confirmed += 1
                else:
                    info.missing += 1

                if entity.lotw_confirmed:
                    info.lotw += 1

                if entity.eqsl_confirmed:
                    info.eqsl += 1

                if entity.paper_confirmed:
                    info.paper += 1

        return dict(sorted(result.items()))

    # ------------------------------------------------------------------

    def band(
        self,
        band: str,
    ) -> BandInfo | None:
        """
        Return statistics for one band.
        """

        return self.statistics().get(band.upper())

    # ------------------------------------------------------------------

    def bands(self) -> list[str]:
        """
        Return all available bands.
        """

        return sorted(self.statistics())

    # ------------------------------------------------------------------

    def worked(
        self,
        band: str,
    ) -> int:
        """
        Return worked DXCC entities for one band.
        """

        info = self.band(band)

        if info is None:
            return 0

        return info.worked

    # ------------------------------------------------------------------

    def confirmed(
        self,
        band: str,
    ) -> int:
        """
        Return confirmed DXCC entities for one band.
        """

        info = self.band(band)

        if info is None:
            return 0

        return info.confirmed

    # ------------------------------------------------------------------

    def missing(
        self,
        band: str,
    ) -> int:
        """
        Return unconfirmed DXCC entities for one band.
        """

        info = self.band(band)

        if info is None:
            return 0

        return info.missing

    # ------------------------------------------------------------------

    def contains(
        self,
        band: str,
    ) -> bool:
        """
        Return True if the band exists.
        """

        return self.band(band) is not None
