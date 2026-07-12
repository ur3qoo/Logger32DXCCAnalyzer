"""
analysis/challenge_analyzer.py

ARRL DXCC Challenge analyzer.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from analysis.band_statistics import BandStatistics
from analysis.dxcc_analyzer import DXCCAnalyzer
from models.challenge_info import ChallengeInfo


class ChallengeAnalyzer:
    """
    Analyze ARRL DXCC Challenge progress.

    The analyzer calculates the number of
    confirmed DXCC entities on each amateur
    radio band and the overall Challenge score.
    """

    # ------------------------------------------------------------------

    def __init__(
        self,
        analyzer: DXCCAnalyzer,
    ) -> None:

        self._dxcc = analyzer
        self._bands = BandStatistics(analyzer)

    # ------------------------------------------------------------------

    @property
    def dxcc(self) -> DXCCAnalyzer:

        return self._dxcc

    # ------------------------------------------------------------------

    @property
    def band_statistics(self) -> BandStatistics:
        """
        Return band statistics.
        """

        return self._bands

    # ------------------------------------------------------------------

    def statistics(self) -> dict[str, ChallengeInfo]:
        """
        Return Challenge statistics for every band.
        """

        result: dict[str, ChallengeInfo] = {}

        for band, info in self._bands.statistics().items():

            result[band] = ChallengeInfo(
                band=band,
                worked=info.worked,
                confirmed=info.confirmed,
                missing=info.missing,
                lotw=info.lotw,
                eqsl=info.eqsl,
                paper=info.paper,
            )

        return result

    # ------------------------------------------------------------------

    @property
    def score(self) -> int:
        """
        Return current DXCC Challenge score.
        """

        return sum(info.challenge for info in self.statistics().values())

    # ------------------------------------------------------------------

    def band(
        self,
        band: str,
    ) -> ChallengeInfo | None:
        """
        Return Challenge information for one band.
        """

        return self.statistics().get(
            band.upper(),
        )

    # ------------------------------------------------------------------

    def bands(self) -> list[str]:
        """
        Return available Challenge bands.
        """

        return sorted(
            self.statistics(),
        )

    # ------------------------------------------------------------------

    def __len__(self) -> int:

        return len(
            self.statistics(),
        )

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:

        return bool(
            self.statistics(),
        )
