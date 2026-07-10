"""
models/token.py

Token model used by the ADIF tokenizer.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from dataclasses import dataclass

from core.token_type import TokenType


@dataclass(slots=True, frozen=True)
class Token:
    """
    Represents one token produced by the tokenizer.

    Parameters
    ----------
    type : TokenType
        Token type.

    name : str | None
        ADIF field name.

    value : str | None
        Field value.

    length : int
        Value length.

    data_type : str | None
        ADIF data_type.

    line : int
        Source line.

    column : int
        Source column.
    """

    type: TokenType

    name: str | None = None

    value: str | None = None

    length: int | None = None

    data_type: str | None = None

    line: int = 0

    column: int = 0

    @property
    def is_field(self) -> bool:
        return self.type is TokenType.FIELD

    @property
    def is_eoh(self) -> bool:
        return self.type is TokenType.EOH

    @property
    def is_eor(self) -> bool:
        return self.type is TokenType.EOR

    @property
    def is_eof(self) -> bool:
        return self.type is TokenType.EOF

    def __len__(self) -> int:
        return self.length or 0

    def __str__(self) -> str:

        if self.type is TokenType.FIELD:

            data_type = f":{self.data_type}" if self.data_type else ""

            return f"<{self.name}:{self.length}" f"{data_type}>{self.value}"
        return self.type.value

    def __repr__(self) -> str:

        return (
            f"Token("
            f"type={self.type.name}, "
            f"name={self.name!r}, "
            f"value={self.value!r}, "
            f"length={self.length}, "
            f"data_type={self.data_type!r}, "
            f"line={self.line}, "
            f"column={self.column})"
        )
