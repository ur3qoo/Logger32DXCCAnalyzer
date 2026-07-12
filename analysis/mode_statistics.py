"""
analysis/mode_statistics.py

Operating mode statistics.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from analysis.statistics_base import StatisticsBase
from models.mode_info import ModeInfo


class ModeStatistics(StatisticsBase[ModeInfo]):
    """
    Statistics grouped by operating modes.
    """

    # ------------------------------------------------------------------

    def statistics(self) -> dict[str, ModeInfo]:
        """
        Build statistics for every operating mode.
        """

        result: dict[str, ModeInfo] = {}

        for entity in self.analyzer.entities_iter():

            for mode in entity.modes:

                info = result.setdefault(
                    mode,
                    ModeInfo(mode=mode),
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

    def mode(
        self,
        mode: str,
    ) -> ModeInfo | None:
        """
        Return statistics for one operating mode.
        """

        return self.statistics().get(mode.upper())

    # ------------------------------------------------------------------

    def modes(self) -> list[str]:
        """
        Return all available operating modes.
        """

        return sorted(self.statistics())

    # ------------------------------------------------------------------

    def worked(
        self,
        mode: str,
    ) -> int:
        """
        Return worked DXCC entities for one mode.
        """

        info = self.mode(mode)

        if info is None:
            return 0

        return info.worked

    # ------------------------------------------------------------------

    def confirmed(
        self,
        mode: str,
    ) -> int:
        """
        Return confirmed DXCC entities for one mode.
        """

        info = self.mode(mode)

        if info is None:
            return 0

        return info.confirmed

    # ------------------------------------------------------------------

    def missing(
        self,
        mode: str,
    ) -> int:
        """
        Return unconfirmed DXCC entities for one mode.
        """

        info = self.mode(mode)

        if info is None:
            return 0

        return info.missing

    # ------------------------------------------------------------------

    def contains(
        self,
        mode: str,
    ) -> bool:
        """
        Return True if the mode exists.
        """

        return self.mode(mode) is not None
