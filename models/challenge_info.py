"""
models/challenge_info.py

DXCC Challenge statistics model.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ChallengeInfo:
    """
    Statistics for one amateur radio band
    used in the ARRL DXCC Challenge.
    """

    band: str

    worked: int = 0

    confirmed: int = 0

    missing: int = 0

    lotw: int = 0

    eqsl: int = 0

    paper: int = 0

    # --------------------------------------------------------------

    @property
    def completion(self) -> float:
        """
        Return confirmation percentage.
        """

        if self.worked == 0:
            return 0.0

        return self.confirmed * 100.0 / self.worked

    # --------------------------------------------------------------

    @property
    def challenge(self) -> int:
        """
        Number of confirmed entities counted
        toward DXCC Challenge.
        """

        return self.confirmed

    # --------------------------------------------------------------

    def __bool__(self) -> bool:

        return self.worked > 0
