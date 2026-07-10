"""
core/parser.py

High-performance ADIF parser.

Builds AdifRecord objects from tokenizer tokens.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import Never

from core.exceptions import ParserError
from core.token_type import TokenType
from core.tokenizer import Tokenizer
from models.adif_record import AdifRecord
from models.token import Token


class Parser:
    """
    ADIF parser.

    Converts a stream of tokens into AdifRecord objects.
    """

    def __init__(self, tokenizer: Tokenizer) -> None:

        self._tokenizer = tokenizer

        self._current: Token | None = None

        self._header_read = False

    # ---------------------------------------------------------

    @property
    def location(self) -> tuple[int, int]:

        return self._tokenizer.location

    # ---------------------------------------------------------

    def _next(self) -> Token:
        """
        Read next token.
        """

        self._current = self._tokenizer.next_token()

        return self._current

    # ---------------------------------------------------------

    def _error(self, message: str) -> Never:

        line, column = self.location

        raise ParserError(f"{message} " f"(line {line}, column {column})")

    # ---------------------------------------------------------

    def next_record(self) -> AdifRecord | None:
        """
        Read next ADIF record.

        Returns
        -------
        AdifRecord | None
        Next record or None if EOF.
        """

        #
        # Skip ADIF header only once.
        #

        if not self._header_read:
            self._parse_header()

        #
        # Read first token of the next record.
        #

        token = self._next()

        #
        # End of file.
        #

        if token.type is TokenType.EOF:
            return None

        #
        # Every record must begin with FIELD.
        #

        if token.type is not TokenType.FIELD:
            self._error("Expected ADIF field")

        return self._parse_record(token)

    # -------------------------------------------------------------

    def _parse_header(self) -> None:
        """
        Skip ADIF header.

        Reads tokens until <EOH> or EOF.
        """

        while True:

            token = self._next()

            #
            # End of file
            #

            if token.type is TokenType.EOF:

                self._header_read = True

                return

            #
            # End of header
            #

            if token.type is TokenType.EOH:

                self._header_read = True

                return

            #
            # Header consists only of FIELD tokens.
            #

            if token.type is not TokenType.FIELD:

                self._error("Unexpected token while reading ADIF header")

            # -------------------------------------------------------------

    def _parse_record(
        self,
        first_token: Token,
    ) -> AdifRecord | None:
        """
        Parse one ADIF record.
        """

        record = AdifRecord()

        token = first_token

        while True:

            #
            # Ordinary field
            #

            if token.type is TokenType.FIELD:

                if token.name is None:
                    self._error("Field name is missing")

                name = token.name

                record.set(
                    name,
                    token.value or "",
                )

            #
            # End of record
            #

            elif token.type is TokenType.EOR:

                return record

            #
            # Unexpected EOF
            #

            elif token.type is TokenType.EOF:

                #
                # ADIF allows the last record
                # to end without <EOR>.
                #

                if record:
                    return record

                return None

            else:

                self._error(f"Unexpected token '{token.type.name}'")

            token = self._next()

    # -------------------------------------------------------------

    def __iter__(self) -> Iterator[AdifRecord]:
        return self

    # -------------------------------------------------------------

    def __next__(self) -> AdifRecord:

        record = self.next_record()

        if record is None:
            raise StopIteration

        return record
