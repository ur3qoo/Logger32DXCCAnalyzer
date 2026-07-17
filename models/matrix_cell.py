"""
models/matrix_cell.py

DXCC matrix cell.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class MatrixCell:
    """
    One Band/Mode matrix cell.
    """

    worked: bool = False

    confirmed: bool = False

    lotw: bool = False

    eqsl: bool = False

    paper: bool = False

    last_qso: datetime | None = None

    # ------------------------------------------------------------------

    @property
    def missing(self) -> bool:
        """
        Return True if QSO exists but is not confirmed.
        """

        return self.worked and not self.confirmed

    # ------------------------------------------------------------------

    @property
    def challenge(self) -> bool:
        """
        Return True if Challenge credit is available.
        """

        return self.confirmed

    # ------------------------------------------------------------------

    def clear(self) -> None:
        """
        Reset cell.
        """

        self.worked = False
        self.confirmed = False
        self.lotw = False
        self.eqsl = False
        self.paper = False
        self.last_qso = None

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:
        """
        Cell exists if at least one QSO was worked.
        """

        return self.worked

    @property
    def has_qsl(self) -> bool:
        """
        Return True if any QSL confirmation exists.
        """

        return self.lotw or self.eqsl or self.paper

    @property
    def needs_confirmation(self) -> bool:
        """
        Return True if worked but not confirmed.
        """

        return self.worked and not self.has_qsl
