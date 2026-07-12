"""
models/mode_info.py

Operating mode statistics model.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ModeInfo:
    """
    Statistics for one operating mode.
    """

    mode: str

    worked: int = 0

    confirmed: int = 0

    missing: int = 0

    lotw: int = 0

    eqsl: int = 0

    paper: int = 0

    # ------------------------------------------------------------------

    @property
    def completion(self) -> float:
        """
        Confirmation percentage.
        """

        if self.worked == 0:
            return 0.0

        return self.confirmed * 100.0 / self.worked

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:
        """
        Return True if the mode contains at least one worked entity.
        """

        return self.worked > 0
