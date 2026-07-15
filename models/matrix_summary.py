"""
models/matrix_summary.py

Matrix summary information.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class MatrixSummary:
    """
    Summary information about the matrix.
    """

    worked: int = 0

    confirmed: int = 0

    missing: int = 0

    bands: int = 0

    modes: int = 0

    cells: int = 0
    
    # ------------------------------------------------------------------

    @property
    def completion(self) -> float:
        """
        Return confirmation percentage.
        """

        if self.worked == 0:
            return 0.0

        return (
            self.confirmed
            / self.worked
            * 100.0
        )