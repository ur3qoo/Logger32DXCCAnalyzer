"""
models/adif_record.py

ADIF record model.

Represents one QSO record from an ADIF file.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from collections.abc import (
    ItemsView,
    Iterator,
    KeysView,
    ValuesView,
)
from dataclasses import dataclass, field


@dataclass(slots=True)
class AdifRecord:
    """
    Represents one ADIF record.

    Stores all ADIF fields in a case-insensitive dictionary.
    """

    fields: dict[str, str] = field(default_factory=dict)

    # ------------------------------------------------------------------

    def set(self, name: str, value: str) -> None:
        """
        Set field value.
        """

        self.fields[name.upper()] = value

    # ------------------------------------------------------------------

    def get(
        self,
        name: str,
        default: str | None = None,
    ) -> str | None:
        """
        Get field value.
        """

        return self.fields.get(name.upper(), default)

    # ------------------------------------------------------------------

    def contains(self, name: str) -> bool:
        """
        Check whether a field exists.
        """

        return name.upper() in self.fields

    # ------------------------------------------------------------------

    def remove(self, name: str) -> None:
        """
        Remove field if it exists.
        """

        self.fields.pop(name.upper(), None)

    # ------------------------------------------------------------------

    def clear(self) -> None:
        """
        Remove all fields.
        """

        self.fields.clear()

    # ------------------------------------------------------------------

    def update(self, values: dict[str, str]) -> None:
        """
        Update multiple fields.
        """

        for key, value in values.items():
            self.set(key, value)

    # ------------------------------------------------------------------

    def keys(self) -> KeysView[str]:
        """
        Return field names.
        """
        return self.fields.keys()

    # ------------------------------------------------------------------

    def values(self) -> ValuesView[str]:
        """
        Return field values.
        """
        return self.fields.values()

    # ------------------------------------------------------------------

    def items(self) -> ItemsView[str, str]:
        """
        Return field items.
        """
        return self.fields.items()

    # ------------------------------------------------------------------

    def copy(self) -> AdifRecord:
        """
        Return a copy of the record.
        """

        record = AdifRecord()

        record.fields = self.fields.copy()

        return record

    # ------------------------------------------------------------------

    def __getitem__(self, name: str) -> str:
        return self.fields[name.upper()]

    # ------------------------------------------------------------------

    def __setitem__(self, name: str, value: str) -> None:
        self.fields[name.upper()] = value

    # ------------------------------------------------------------------

    def __contains__(self, name: object) -> bool:
        if not isinstance(name, str):
            return False

        return name.upper() in self.fields

    # ------------------------------------------------------------------

    def __iter__(self) -> Iterator[str]:
        return iter(self.fields)

    # ------------------------------------------------------------------

    def __len__(self) -> int:
        return len(self.fields)

    # ------------------------------------------------------------------

    def __bool__(self) -> bool:
        return bool(self.fields)

    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        return f"AdifRecord(" f"{self.fields!r}" f")"

    # ------------------------------------------------------------------

    def to_adif(self) -> str:
        """
        Convert record to ADIF representation.

        Returns
        -------
        str
            ADIF record terminated by <EOR>.
        """

        parts: list[str] = []

        for name, value in self.items():

            text = str(value)

            parts.append(f"<{name}:{len(text)}>{text}")

        parts.append("<EOR>")

        return "".join(parts)
