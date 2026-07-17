"""
models/award_status.py

Award status model.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class AwardStatus:
    """
    Status of one award entity.
    """

    entity: str

    worked: bool = False

    confirmed: bool = False

    lotw: bool = False

    eqsl: bool = False

    paper: bool = False

    qso_count: int = 0

    bands: set[str] = field(default_factory=set)

    modes: set[str] = field(default_factory=set)

    # ------------------------------------------------------------------

    @property
    def missing(self) -> bool:
        """
        Return True if worked but not confirmed.
        """

        return self.worked and not self.confirmed

    # ------------------------------------------------------------------

    @property
    def band_count(self) -> int:
        """
        Return number of worked bands.
        """

        return len(self.bands)

    # ------------------------------------------------------------------

    @property
    def mode_count(self) -> int:
        """
        Return number of worked modes.
        """

        return len(self.modes)

    # ------------------------------------------------------------------

    def add_band(
        self,
        band: str,
    ) -> None:
        """
        Add one worked band.
        """

        self.bands.add(
            band.upper(),
        )

    # ------------------------------------------------------------------

    def add_mode(
        self,
        mode: str,
    ) -> None:
        """
        Add one worked mode.
        """

        self.modes.add(
            mode.upper(),
        )

    # ------------------------------------------------------------------

    def increment_qso(self) -> None:
        """
        Increment QSO counter.
        """

        self.qso_count += 1

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:

        return self.worked
