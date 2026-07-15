"""
analysis/matrix_analyzer.py

DXCC Matrix analyzer.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from analysis.dxcc_analyzer import DXCCAnalyzer
from models.band_mode import BandMode
from models.matrix_cell import MatrixCell
from models.matrix_summary import MatrixSummary

class MatrixAnalyzer:
    """
    Build DXCC Band/Mode matrix.
    """

    # ------------------------------------------------------------------

    def __init__(
        self,
        analyzer: DXCCAnalyzer,
    ) -> None:

        self._dxcc = analyzer

        self.clear()

        self.build()

    # ------------------------------------------------------------------

    def clear(self) -> None:
        """
        Remove matrix.
        """

        self._matrix: dict[
            BandMode,
            MatrixCell,
        ] = {}

    # ------------------------------------------------------------------

    @property
    def dxcc(self) -> DXCCAnalyzer:
        """
        Return DXCC analyzer.
        """

        return self._dxcc

    # ------------------------------------------------------------------

    @property
    def matrix(
        self,
    ) -> dict[
        BandMode,
        MatrixCell,
    ]:
        """
        Return matrix.
        """

        return dict(self._matrix)

    # ------------------------------------------------------------------

    def add(
        self,
        band_mode: BandMode,
        cell: MatrixCell,
    ) -> None:
        """
        Add one matrix cell.
        """

        self._matrix[band_mode] = cell

    # ------------------------------------------------------------------

    def cell(
        self,
        band: str,
        mode: str,
    ) -> MatrixCell | None:
        """
        Return one matrix cell.
        """

        return self._matrix.get(
            BandMode(
                band,
                mode,
            )
        )

    # ------------------------------------------------------------------

    def worked(self) -> list[BandMode]:
        """
        Return worked Band/Mode combinations.
        """

        return sorted(
            band_mode for band_mode, cell in self._matrix.items() if cell.worked
        )

    # ------------------------------------------------------------------

    def missing(self) -> list[BandMode]:
        """
        Return unconfirmed Band/Mode combinations.
        """

        return sorted(
            band_mode for band_mode, cell in self._matrix.items() if cell.missing
        )

    # ------------------------------------------------------------------

    def build(self) -> None:
        """
        Build matrix from DXCC analyzer.
        """

        self.clear()

        for entity in self._dxcc.entities():

            info = self._dxcc.entity(entity)

            if info is None:
                continue

            for band_mode in info.band_modes:

                cell = MatrixCell()

                cell.worked = True

                cell.confirmed = info.confirmed

                self._matrix[band_mode] = cell

    # ------------------------------------------------------------------

    def bands(self) -> list[str]:
        """
        Return all bands present in the matrix.
        """

        return sorted({band_mode.band for band_mode in self._matrix})

    # ------------------------------------------------------------------

    def modes(self) -> list[str]:
        """
        Return all modes present in the matrix.
        """

        return sorted({band_mode.mode for band_mode in self._matrix})

# ------------------------------------------------------------------

    def has_band(
        self,
        band: str,
    ) -> bool:
        """
        Return True if the band exists in the matrix.
        """

        return band.upper() in self.bands()

# ------------------------------------------------------------------

    def has_mode(
        self,
        mode: str,
    ) -> bool:
        """
        Return True if the mode exists in the matrix.
        """

        return mode.upper() in self.modes()

    # ------------------------------------------------------------------

    def worked_count(self) -> int:
        """
        Return number of worked Band/Mode combinations.
        """

        return sum(
            1
            for cell in self._matrix.values()
            if cell.worked
        )
    # ------------------------------------------------------------------

    def confirmed_count(self) -> int:
        """
        Return number of confirmed Band/Mode combinations.
        """

        return sum(
            1
            for cell in self._matrix.values()
            if cell.confirmed
        )

    # ------------------------------------------------------------------

    def missing_count(self) -> int:
        """
        Return number of missing Band/Mode combinations.
        """

        return sum(
            1
            for cell in self._matrix.values()
            if cell.missing
        )

# ------------------------------------------------------------------

    def cell_count(self) -> int:
        """
        Return total number of matrix cells.
        """

        return len(self._matrix)

# ------------------------------------------------------------------

    def is_empty(self) -> bool:
        """
        Return True if the matrix is empty.
        """

        return not self._matrix

# ------------------------------------------------------------------

    def summary(self) -> MatrixSummary:
        """
        Return matrix summary.
        """

        return MatrixSummary(
            worked=self.worked_count(),
            confirmed=self.confirmed_count(),
            missing=self.missing_count(),
            bands=len(self.bands()),
            modes=len(self.modes()),
            cells=self.cell_count(),
        )

    # ------------------------------------------------------------------

    def __len__(self) -> int:

        return len(
            self._matrix,
        )

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:

        return bool(
            self._matrix,
        )
