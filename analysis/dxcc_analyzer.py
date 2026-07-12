"""
analysis/dxcc_analyzer.py

DXCC analyzer.

Collects information about worked DXCC entities.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from collections.abc import Iterator

from analysis.confirmation_analyzer import ConfirmationAnalyzer
from models.adif_record import AdifRecord
from models.dxcc_entity import DXCCEntity


class DXCCAnalyzer:
    """
    Analyze DXCC entities.

    The analyzer stores aggregated information about
    worked DXCC entities.

    Notes
    -----
    Only basic functionality is implemented.
    Confirmation analysis is added later.
    """

    # ------------------------------------------------------------------

    def __init__(self) -> None:

        self.clear()

    # ------------------------------------------------------------------

    def clear(self) -> None:
        """
        Remove all collected information.
        """

        self._entities: dict[int, DXCCEntity] = {}

    # ------------------------------------------------------------------

    @property
    def count(self) -> int:
        """
        Number of worked DXCC entities.
        """

        return len(self._entities)

    # ------------------------------------------------------------------

    @property
    def confirmed_count(self) -> int:
        """
        Number of confirmed DXCC entities.
        """

        return len(self.confirmed())

    # ------------------------------------------------------------------

    @property
    def missing_count(self) -> int:
        """
        Number of unconfirmed DXCC entities.
        """

        return len(self.missing())

    # ------------------------------------------------------------------

    @property
    def qso_count(self) -> int:
        """
        Total number of QSOs.
        """

        return sum(entity.qso_count for entity in self._entities.values())

    # ------------------------------------------------------------------

    def add(self, record: AdifRecord) -> None:
        """
        Add one ADIF record.

        Parameters
        ----------
        record : AdifRecord
            ADIF record.
        """

        dxcc = record.get("DXCC")

        if dxcc is None:
            return

        try:
            entity = int(dxcc)
        except ValueError:
            return

        info = self._entities.setdefault(
            entity,
            DXCCEntity(),
        )

        #
        # Callsign
        #
        if call := record.get("CALL"):
            info.add_call(call)

        #
        # Band
        #
        if band := record.get("BAND"):
            info.add_band(band)

        #
        # Mode
        #
        if mode := record.get("MODE"):
            info.add_mode(mode)

        #
        # Band/Mode combination
        #

        if band and mode:
            info.add_band_mode(
                band,
                mode,
            )

        #
        # Count QSO
        #

        info.increment_qso()

        ConfirmationAnalyzer.analyze(
            info,
            record,
        )

    # ------------------------------------------------------------------
    def worked(self) -> list[int]:
        """
        Return worked DXCC entities.
        """

        return sorted(self._entities.keys())

    # ------------------------------------------------------------------

    def confirmed(self) -> list[int]:
        """
        Return confirmed DXCC entities.
        """
        return sorted(
            dxcc for dxcc, entity in self._entities.items() if entity.confirmed
        )

    # ------------------------------------------------------------------

    def missing(self) -> list[int]:
        """
        Return unconfirmed DXCC entities.
        """

        return sorted(
            dxcc for dxcc, entity in self._entities.items() if not entity.confirmed
        )

    # ------------------------------------------------------------------

    def entities(self) -> list[int]:
        """
        Return worked DXCC entities.

        Returns
        -------
        list[int]
            Sorted DXCC entity numbers.
        """

        return self.worked()

    # ------------------------------------------------------------------

    def entity(
        self,
        dxcc: int,
    ) -> DXCCEntity | None:
        """
        Return information about one DXCC entity.

        Parameters
        ----------
        dxcc : int
            DXCC entity number.

        Returns
        -------
        DXCCEntity | None
            Entity information or None if it does not exist.
        """

        return self._entities.get(dxcc)

    # ------------------------------------------------------------------

    def __len__(self) -> int:
        """
        Return number of worked DXCC entities.
        """

        return self.count

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:

        return bool(self._entities)

    # ------------------------------------------------------------------

    def entities_iter(
        self,
    ) -> Iterator[DXCCEntity]:
        """
        Iterate over all DXCC entities.
        """

        return iter(self._entities.values())
