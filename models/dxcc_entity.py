"""
models/dxcc_entity.py

DXCC entity model.

Stores aggregated information collected from ADIF records
for one DXCC entity.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from models.band_mode import BandMode


@dataclass(slots=True)
class DXCCEntity:
    """
    Aggregated information about one DXCC entity.
    """

    # -------------------------------------------------------------
    # Worked information
    # -------------------------------------------------------------

    calls: set[str] = field(default_factory=set)

    bands: set[str] = field(default_factory=set)

    modes: set[str] = field(default_factory=set)

    _band_modes: set[BandMode] = field(default_factory=set)

    qso_count: int = 0

    # -------------------------------------------------------------
    # Confirmations
    # -------------------------------------------------------------

    lotw_confirmed: bool = False

    eqsl_confirmed: bool = False

    paper_confirmed: bool = False

    # -------------------------------------------------------------
    # Dates
    # -------------------------------------------------------------

    first_qso: date | None = None

    last_qso: date | None = None

    # -------------------------------------------------------------

    @property
    def confirmed(self) -> bool:
        """
        Return True if the entity is confirmed
        by any supported confirmation method.
        """

        return self.lotw_confirmed or self.eqsl_confirmed or self.paper_confirmed

    # -------------------------------------------------------------

    def add_call(self, call: str) -> None:
        """
        Register worked callsign.
        """

        self.calls.add(call)

    # -------------------------------------------------------------

    def add_band(self, band: str) -> None:
        """
        Register worked band.
        """

        self.bands.add(band)

    # -------------------------------------------------------------

    def add_mode(self, mode: str) -> None:
        """
        Register worked mode.
        """

        self.modes.add(mode)

    # ------------------------------------------------------------------

    def add_band_mode(
        self,
        band: str,
        mode: str,
    ) -> None:
        """
        Add one band/mode combination.
        """

        self._band_modes.add(
            BandMode(
                band,
                mode,
            )
        )

    # ------------------------------------------------------------------

    def has_band_mode(
        self,
        band: str,
        mode: str,
    ) -> bool:
        """
        Check whether this band/mode combination exists.
        """

        return (
            BandMode(
                band,
                mode,
            )
            in self._band_modes
        )

    # ------------------------------------------------------------------

    @property
    def band_modes(self) -> frozenset[BandMode]:
        """
        Return all worked band/mode combinations.
        """

        return frozenset(self._band_modes)

    # ------------------------------------------------------------------

    def band_modes_for_band(
        self,
        band: str,
    ) -> set[str]:
        """
        Return all modes worked on one band.
        """

        band = band.upper()

        return {item.mode for item in self._band_modes if item.band == band}

    # ------------------------------------------------------------------

    def band_modes_for_mode(
        self,
        mode: str,
    ) -> set[str]:
        """
        Return all bands worked in one mode.
        """

        mode = mode.upper()

        return {item.band for item in self._band_modes if item.mode == mode}

    # -------------------------------------------------------------

    def increment_qso(self) -> None:
        """
        Increase QSO counter.
        """

        self.qso_count += 1

    # -------------------------------------------------------------

    def clear_confirmations(self) -> None:
        """
        Clear all confirmations.
        """

        self.lotw_confirmed = False
        self.eqsl_confirmed = False
        self.paper_confirmed = False
        self._band_modes.clear()

    # -------------------------------------------------------------

    def __len__(self) -> int:
        """
        Number of QSOs.
        """

        return self.qso_count

    # -------------------------------------------------------------

    def __bool__(self) -> bool:
        """
        Entity contains at least one QSO.
        """

        return self.qso_count > 0
