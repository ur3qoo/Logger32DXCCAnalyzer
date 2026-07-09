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
from enum import Enum, auto


class TokenType(Enum):
    """
    Types of tokens returned by the tokenizer.
    """

    FIELD = auto()
    EOH = auto()
    EOR = auto()
    EOF = auto()
    ERROR = auto()


@dataclass(slots=True, frozen=True)
class Token:
    """
    Represents one token produced by the tokenizer.

    Parameters
    ----------
    token_type : TokenType
        Token type.

    name : str | None
        ADIF field name.

    value : str | None
        Field value.

    length : int
        Value length.

    datatype : str | None
        ADIF datatype.

    line : int
        Source line.

    column : int
        Source column.
    """

    token_type: TokenType

    name: str | None = None

    value: str | None = None

    length: int = 0

    datatype: str | None = None

    line: int = 0

    column: int = 0

    @property
    def is_field(self) -> bool:
        return self.token_type is TokenType.FIELD

    @property
    def is_eoh(self) -> bool:
        return self.token_type is TokenType.EOH

    @property
    def is_eor(self) -> bool:
        return self.token_type is TokenType.EOR

    @property
    def is_eof(self) -> bool:
        return self.token_type is TokenType.EOF

    @property
    def is_error(self) -> bool:
        return self.token_type is TokenType.ERROR

    def __len__(self) -> int:
        return self.length

    def __bool__(self) -> bool:
        return self.token_type is not TokenType.ERROR

    def __str__(self) -> str:

        if self.token_type is TokenType.FIELD:

            datatype = (
                f":{self.datatype}"
                if self.datatype
                else ""
            )

            return (
                f"<{self.name}:{self.length}"
                f"{datatype}>{self.value}"
            )

        return self.token_type.name

    def __repr__(self) -> str:

        return (
            f"Token("
            f"type={self.token_type.name}, "
            f"name={self.name!r}, "
            f"value={self.value!r}, "
            f"length={self.length}, "
            f"datatype={self.datatype!r}, "
            f"line={self.line}, "
            f"column={self.column})"
        )
