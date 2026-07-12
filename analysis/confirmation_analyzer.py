"""
analysis/confirmation_analyzer.py

DXCC confirmation analyzer.

Updates DXCCEntity confirmation status
using ADIF confirmation fields.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from models.adif_record import AdifRecord
from models.dxcc_entity import DXCCEntity


class ConfirmationAnalyzer:
    """
    Analyze QSL confirmations.

    Supported confirmation methods

    - LoTW
    - eQSL
    - Paper QSL
    """

    # ------------------------------------------------------------------

    @staticmethod
    def analyze(
        entity: DXCCEntity,
        record: AdifRecord,
    ) -> None:
        """
        Update DXCC confirmation information.
        """

        if ConfirmationAnalyzer._is_confirmed(record.get("LOTW_QSL_RCVD")):
            entity.lotw_confirmed = True

        if ConfirmationAnalyzer._is_confirmed(record.get("EQSL_QSL_RCVD")):
            entity.eqsl_confirmed = True

        if ConfirmationAnalyzer._is_confirmed(record.get("QSL_RCVD")):
            entity.paper_confirmed = True

    # ------------------------------------------------------------------

    @staticmethod
    def _is_confirmed(
        value: str | None,
    ) -> bool:
        """
        Return True if ADIF confirmation value
        means confirmed.
        """

        if value is None:
            return False

        return value.strip().upper() == "Y"
