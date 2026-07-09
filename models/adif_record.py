"""
models/adif_record.py

Represents a complete ADIF record (QSO).

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from collections import OrderedDict
from collections.abc import Iterator
from copy import deepcopy

from .adif_field import AdifField


class AdifRecord:
    """
    Represents one ADIF record.

    Stores all ADIF fields preserving
    their original order.
    """

    def __init__(self) -> None:

        self.fields: OrderedDict[str, AdifField] = OrderedDict()

    # -------------------------------------------------------
    # Basic methods
    # -------------------------------------------------------

    def add(self, field: AdifField) -> None:
        """
        Add ADIF field.

        Parameters
        ----------
        field : AdifField
        """

        self.fields[field.name] = field

    def set(
        self,
        name: str,
        value: str,
        datatype: str | None = None
    ) -> None:
        """
        Create or update field.
        """

        field = AdifField(
            name=name,
            value=value,
            datatype=datatype,
        )

        self.fields[field.name] = field

    def get(
        self,
        name: str,
        default: str | None = None
    ) -> str | None:
        """
        Return field value.
        """

        field = self.fields.get(name.upper())

        if field is None:
            return default

        return field.value

    def get_field(
        self,
        name: str
    ) -> AdifField | None:
        """
        Return AdifField object.
        """

        return self.fields.get(name.upper())

    def remove(self, name: str) -> None:
        """
        Remove field.
        """

        self.fields.pop(name.upper(), None)

    def clear(self) -> None:
        """
        Remove all fields.
        """

        self.fields.clear()

    def has(self, name: str) -> bool:
        """
        Check field exists.
        """

        return name.upper() in self.fields

    # -------------------------------------------------------
    # Properties
    # -------------------------------------------------------

    @property
    def call(self) -> str | None:
        return self.get("CALL")

    @property
    def band(self) -> str | None:
        return self.get("BAND")

    @property
    def mode(self) -> str | None:
        return self.get("MODE")

    @property
    def dxcc(self) -> str | None:
        return self.get("DXCC")

    @property
    def date(self) -> str | None:
        return self.get("QSO_DATE")

    @property
    def time(self) -> str | None:
        return self.get("TIME_ON")

    @property
    def freq(self) -> str | None:
        return self.get("FREQ")

    # -------------------------------------------------------
    # Export
    # -------------------------------------------------------

    def to_adif(self) -> str:
        """
        Convert record to ADIF.
        """

        return "".join(
            field.to_adif()
            for field in self.fields.values()
        )

    def to_dict(self) -> dict[str, str]:
        """
        Convert to dictionary.
        """

        return {
            name: field.value
            for name, field in self.fields.items()
        }

    @classmethod
    def from_dict(
        cls,
        values: dict[str, str]
    ) -> AdifRecord:
        """
        Create record from dictionary.
        """

        record = cls()

        for name, value in values.items():

            record.set(name, value)

        return record

    # -------------------------------------------------------
    # Copy
    # -------------------------------------------------------

    def copy(self) -> AdifRecord:
        """
        Deep copy.
        """

        new_record = AdifRecord()

        new_record.fields = deepcopy(self.fields)

        return new_record

    # -------------------------------------------------------
    # Magic methods
    # -------------------------------------------------------

    def __contains__(self, item: str) -> bool:

        return item.upper() in self.fields

    def __getitem__(
        self,
        item: str
    ) -> str | None:

        return self.get(item)

    def __setitem__(
        self,
        key: str,
        value: str
    ) -> None:

        self.set(key, value)

    def __len__(self) -> int:

        return len(self.fields)

    def __iter__(self) -> Iterator[AdifField]:

        return iter(self.fields.values())

    def __repr__(self) -> str:

        call = self.call or "UNKNOWN"

        return f"AdifRecord(CALL='{call}', fields={len(self.fields)})"

    def __str__(self) -> str:

        lines = []

        for field in self.fields.values():

            lines.append(str(field))

        return "\n".join(lines)
