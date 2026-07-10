"""
core/tokenizer.py

High-performance tokenizer for ADIF files.

Converts a character stream into a sequence of ADIF tokens.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Never

from core.character_stream import CharacterStream
from core.exceptions import TokenizerError
from core.token_type import TokenType
from models.token import Token


class Tokenizer:
    """
    ADIF tokenizer.

    Reads characters from CharacterStream and converts them
    into Token objects.

    The tokenizer knows nothing about ADIF records.
    It only recognizes lexical elements.

    Parameters
    ----------
    stream : CharacterStream
        Source character stream.
    """

    def __init__(self, stream: CharacterStream) -> None:
        self._stream = stream

    # -------------------------------------------------------------

    @property
    def location(self) -> tuple[int, int]:
        """
        Current position in the source stream.
        """
        return self._stream.location

    # -------------------------------------------------------------

    def next_token(self) -> Token:
        """
        Read next token.

        Returns
        -------
        Token

        Raises
        ------
        TokenizerError
            If invalid ADIF syntax is encountered.
        """

        self._stream.skip_whitespace()

        if self._stream.eof:
            return self._token(TokenType.EOF)

        ch = self._stream.peek()

        if ch != "<":
            self._error(f"Unexpected character '{ch}'. " "Expected '<'.")

        return self._read_tag()

    # -------------------------------------------------------------

    def _token(
        self,
        token_type: TokenType,
        *,
        name: str | None = None,
        value: str | None = None,
        length: int | None = None,
        data_type: str | None = None,
    ) -> Token:
        """
        Construct Token object.
        """

        line, column = self.location

        return Token(
            type=token_type,
            name=name,
            value=value,
            length=length,
            data_type=data_type,
            line=line,
            column=column,
        )

    # -------------------------------------------------------------

    def _error(self, message: str) -> Never:
        """
        Raise tokenizer exception.
        """
        line, column = self.location

        raise TokenizerError(f"{message} (line {line}, column {column})")

    # -------------------------------------------------------------
    # The following methods will be implemented in Part 2.
    # -------------------------------------------------------------

    def _read_tag(self) -> Token:
        """
        Read one ADIF tag.
        """

        self._stream.expect("<")

        name = self._read_name().upper()

        #
        # Special tag (<EOH>, <EOR>)
        #

        if self._stream.peek() == ">":
            return self._read_special(name)

        #
        # Ordinary field
        #

        return self._read_field(name)

    def _read_special(self, name: str) -> Token:
        """
        Read special ADIF tag.
        """

        self._stream.expect(">")

        if name == "EOH":
            return self._token(TokenType.EOH)

        if name == "EOR":
            return self._token(TokenType.EOR)

        self._error(f"Unknown special tag '{name}'")
        raise AssertionError("Unreachable")

    def _read_field(self, name: str) -> Token:
        """
        Read ordinary ADIF field.
        """

        self._expect(":")

        length = self._read_length()

        data_type: str | None = None

        #
        # Optional datatype
        #

        if self._stream.match(":"):
            data_type = self._read_data_type()

        self._expect(">")

        value = self._read_value(length)

        return self._token(
            TokenType.FIELD,
            name=name,
            value=value,
            length=length,
            data_type=data_type,
        )

    def _read_name(self) -> str:

        return self._read_required(
            lambda: self._stream.read_while(lambda ch: ch.isalnum() or ch == "_"),
            "Expected field name",
        )

    def _read_length(self) -> int:
        """
        Read field length.
        """
        digits = self._stream.read_while(str.isdigit)

        if not digits:
            self._error("Expected field length")

        try:
            length = int(digits)

        except ValueError as exc:
            raise TokenizerError(f"Invalid field length '{digits}'") from exc

        if length < 0:
            self._error("Negative field length")

        return length

    def _read_data_type(self) -> str | None:
        """
        Read optional ADIF data type.
        """
        data_type = self._stream.read_while(lambda ch: ch.isalnum() or ch == "_")

        if not data_type:
            self._error("Expected ADIF datatype")

        return data_type.upper()

    def _read_value(self, length: int) -> str:
        """
        Read field value.
        """

        try:
            return self._stream.read_exact(length)

        except EOFError as exc:
            self._error("Unexpected end of file while reading field value")
            raise AssertionError("Unreachable") from exc

    def _expect(self, ch: str) -> None:
        """
        Consume required character.
        """

        try:
            self._stream.expect(ch)

        except ValueError as exc:
            self._error(str(exc))

    def _read_required(
        self,
        reader: Callable[[], str],
        message: str,
    ) -> str:
        """
        Execute reader and ensure it returns a non-empty string.
        """

        text = reader()

        if not text:
            self._error(message)

        return text
