"""
models/band_mode.py

Band/Mode combination.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True, order=True)
class BandMode:
    """
    Amateur radio band/mode combination.

    Examples
    --------
    20M / CW

    40M / SSB

    15M / FT8
    """

    band: str

    mode: str

    # ------------------------------------------------------------------

    def __post_init__(self) -> None:
        """
        Normalize values.
        """

        object.__setattr__(
            self,
            "band",
            self.band.upper().strip(),
        )

        object.__setattr__(
            self,
            "mode",
            self.mode.upper().strip(),
        )

    # ------------------------------------------------------------------
    def __str__(self) -> str:
        """
        Human-readable representation.
        """

        return f"{self.band}/{self.mode}"

    # ------------------------------------------------------------------
    def __repr__(self) -> str:

        return f"BandMode(" f"band={self.band!r}, " f"mode={self.mode!r})"

    # -------------------------------------------------------------

    @property
    def key(self) -> tuple[str, str]:
        """
        Tuple representation used for sorting.
        """

        return (
            self.band,
            self.mode,
        )
