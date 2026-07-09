"""
models/adif_header.py

Represents ADIF file header.

The header contains all fields before the <EOH> tag.

Compatible with ADIF 3.x and Logger32.
"""

from __future__ import annotations

from collections import OrderedDict
from collections.abc import Iterator
from copy import deepcopy

from .adif_field import AdifField


class AdifHeader:
    """
    Represents the ADIF header.

    Stores all header fields preserving their order.
    """

    def __init__(self) -> None:

        self.fields: OrderedDict[str, AdifField] = OrderedDict()

        # Original header text (optional)
        self.raw_text: str = ""

    # -------------------------------------------------
    # Basic methods
    # -------------------------------------------------

    def add(self, field: AdifField) -> None:
        """Add a header field."""
        self.fields[field.name] = field

    def set(
        self,
        name: str,
        value: str,
        datatype: str | None = None,
    ) -> None:
        """Create or update a header field."""

        field = AdifField(
            name=name,
            value=value,
            datatype=datatype,
        )

        self.fields[field.name] = field

    def get(
        self,
        name: str,
        default: str | None = None,
    ) -> str | None:
        """Return field value."""

        field = self.fields.get(name.upper())

        if field is None:
            return default

        return field.value

    def get_field(
        self,
        name: str,
    ) -> AdifField | None:
        """Return AdifField object."""

        return self.fields.get(name.upper())

    def has(self, name: str) -> bool:
        """Check if field exists."""

        return name.upper() in self.fields

    def remove(self, name: str) -> None:
        """Remove field."""

        self.fields.pop(name.upper(), None)

    def clear(self) -> None:
        """Remove all header fields."""

        self.fields.clear()

        self.raw_text = ""

    # -------------------------------------------------
    # Standard ADIF properties
    # -------------------------------------------------

    @property
    def adif_version(self) -> str | None:
        return self.get("ADIF_VER")

    @property
    def program(self) -> str | None:
        return self.get("PROGRAMID")

    @property
    def program_version(self) -> str | None:
        return self.get("PROGRAMVERSION")

    @property
    def created_timestamp(self) -> str | None:
        return self.get("CREATED_TIMESTAMP")

    # -------------------------------------------------
    # Export
    # -------------------------------------------------

    def to_adif(self) -> str:
        """
        Convert header to ADIF.

        Returns
        -------
        str
        """

        text = ""

        for field in self.fields.values():
            text += field.to_adif() + "\n"

        text += "<EOH>\n"

        return text

    def copy(self) -> AdifHeader:
        """Deep copy."""

        new_header = AdifHeader()

        new_header.fields = deepcopy(self.fields)

        new_header.raw_text = self.raw_text

        return new_header

    # -------------------------------------------------
    # Magic methods
    # -------------------------------------------------

    def __contains__(self, item: str) -> bool:

        return item.upper() in self.fields

    def __getitem__(self, item: str) -> str | None:

        return self.get(item)

    def __setitem__(self, key: str, value: str) -> None:

        self.set(key, value)

    def __len__(self) -> int:

        return len(self.fields)

    def __iter__(self) -> Iterator[AdifField]:

        return iter(self.fields.values())

    def __repr__(self) -> str:

        return (
            f"AdifHeader("
            f"fields={len(self.fields)}, "
            f"program={self.program!r})"
        )

    def __str__(self) -> str:

        return self.to_adif()
