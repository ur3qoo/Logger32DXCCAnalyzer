"""
models/award_summary.py

Award summary model.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class AwardSummary:
    """
    Summary information about one award.
    """

    worked: int = 0

    confirmed: int = 0

    missing: int = 0

    total: int = 0

    # ------------------------------------------------------------------

    @property
    def completion(self) -> float:
        """
        Return completion percentage.
        """

        if self.total == 0:
            return 0.0

        return self.confirmed / self.total * 100.0

    # ------------------------------------------------------------------

    @property
    def remaining(self) -> int:
        """
        Return remaining entities.
        """

        return max(
            0,
            self.total - self.confirmed,
        )
