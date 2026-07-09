"""
core/character_stream.py

Character stream abstraction over Scanner.

Provides convenient methods for reading and looking ahead
without containing any ADIF-specific logic.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from collections.abc import Callable, Iterator

from core.scanner import Scanner


class CharacterStream:
    """
    High-level character stream.

    Wraps Scanner and provides helper methods required
    by the tokenizer.
    """

    def __init__(self, scanner: Scanner) -> None:
        self._scanner = scanner

        self._lookahead: str | None = None

    # ------------------------------------------------------------------

    @property
    def location(self) -> tuple[int, int]:
        """
        Current scanner location.
        """
        return self._scanner.location

    # ------------------------------------------------------------------

    @property
    def eof(self) -> bool:
        """
        End of file.
        """
        return self.peek() == ""

    # ------------------------------------------------------------------

    def peek(self) -> str:
        """
        Return next character without consuming it.
        """

        if self._lookahead is None:
            self._lookahead = self._scanner.next_char()

        return self._lookahead

    # ------------------------------------------------------------------

    def read_char(self) -> str:
        """
        Consume and return next character.
        """

        if self._lookahead is not None:
            ch = self._lookahead
            self._lookahead = None
            return ch

        return self._scanner.next_char()

    # ------------------------------------------------------------------

    def match(self, expected: str) -> bool:
        """
        Consume one character if it matches.

        Returns
        -------
        bool
        """

        if self.peek() != expected:
            return False

        self.read_char()

        return True

    # ------------------------------------------------------------------

    def expect(self, expected: str) -> str:
        """
        Consume required character.

        Raises
        ------
        ValueError
        """

        ch = self.read_char()

        if ch != expected:

            raise ValueError(
                f"Expected '{expected}', got '{ch}' " f"at {self.location}"
            )

        return ch

    # ------------------------------------------------------------------

    def read_while(
        self,
        predicate: Callable[[str], bool],
    ) -> str:
        """
        Read characters while predicate returns True.
        """

        chars: list[str] = []

        while True:
            ch = self.peek()

            if ch == "":
                break

            if not predicate(ch):
                break

            chars.append(self.read_char())

        return "".join(chars)

    # ------------------------------------------------------------------

    def read_until(self, stop: str) -> str:
        """
        Read until stop character.

        Stop character is not consumed.
        """

        chars: list[str] = []

        while True:

            ch = self.peek()

            if ch == "":
                break

            if ch == stop:
                break

            chars.append(self.read_char())

        return "".join(chars)

    # ------------------------------------------------------------------

    def skip_whitespace(self) -> None:
        """
        Skip whitespace characters.
        """

        while True:

            ch = self.peek()

            if ch not in (" ", "\t", "\n", "\r"):
                return

            self.read_char()

        # ------------------------------------------------------------------

        def read_exact(self, length: int) -> str:
            """
            Read exactly 'length' characters.

            Raises
            ------
            EOFError
            If end of stream is reached before enough characters are read.
            """

            chars: list[str] = []

            for _ in range(length):

                ch = self.read_char()

                if ch == "":
                    raise EOFError(f"Unexpected end of stream at {self.location}")

                chars.append(ch)

            return "".join(chars)

        # ------------------------------------------------------------------

        def read_until_any(self, stops: set[str]) -> str:
            """
            Read until any character from 'stops' is encountered.

            Stop character is not consumed.
            """

            chars: list[str] = []

            while True:

                ch = self.peek()

                if ch == "":
                    break

                if ch in stops:
                    break

                chars.append(self.read_char())

            return "".join(chars)

    # ------------------------------------------------------------------

    def __iter__(self) -> Iterator[str]:
        return self

    # ------------------------------------------------------------------

    def __next__(self) -> str:

        ch = self.read_char()

        if ch == "":
            raise StopIteration

        return ch
