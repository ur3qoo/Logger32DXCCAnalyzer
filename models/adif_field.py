"""
models/adif_field.py

ADIF Field Model

Represents a single ADIF field.

Examples
--------
<CALL:5>UR9QQ
<FREQ:9:N>14.074000
<MODE:2>CW
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class AdifField:
    """
    Represents a single ADIF field.

    Parameters
    ----------
    name : str
        ADIF field name.

    value : str
        Field value.

    datatype : str | None
        Optional ADIF datatype (N, D, T, etc.)
    """

    name: str
    value: str = ""
    datatype: str | None = None

    def __post_init__(self) -> None:
        """Normalize field name."""
        self.name = self.name.upper().strip()

        if self.value is None:
            self.value = ""
        else:
            self.value = str(self.value)

        if self.datatype is not None:
            self.datatype = self.datatype.upper().strip()

    @property
    def length(self) -> int:
        """
        Length of field value.

        Returns
        -------
        int
        """
        return len(self.value)

    @property
    def is_empty(self) -> bool:
        """
        Check whether the field has an empty value.

        Returns
        -------
        bool
        """
        return self.value == ""

    def clear(self) -> None:
        """Clear field value."""
        self.value = ""

    def to_adif(self) -> str:
        """
        Convert field to ADIF representation.

        Returns
        -------
        str
        """
        if self.datatype:
            return (
                f"<{self.name}:{self.length}:{self.datatype}>"
                f"{self.value}"
            )

        return f"<{self.name}:{self.length}>{self.value}"

    def copy(self) -> AdifField:
        """
        Create a deep copy.

        Returns
        -------
        AdifField
        """
        return AdifField(
            name=self.name,
            value=self.value,
            datatype=self.datatype,
        )

    def __len__(self) -> int:
        """Length of value."""
        return self.length

    def __bool__(self) -> bool:
        """True if field contains value."""
        return not self.is_empty

    def __str__(self) -> str:
        """Human-readable representation."""
        return f"{self.name}={self.value}"

    def __repr__(self) -> str:
        """Developer representation."""
        return (
            f"AdifField("
            f"name='{self.name}', "
            f"value='{self.value}', "
            f"datatype={self.datatype!r})"
        )

    def __eq__(self, other: object) -> bool:
        """Compare two ADIF fields."""
        if not isinstance(other, AdifField):
            return False

        return (
            self.name == other.name
            and self.value == other.value
            and self.datatype == other.datatype
        )
