"""
core/scanner.py

High-performance buffered scanner for ADIF files.

The scanner reads the file in fixed-size blocks and provides
character-by-character access for the tokenizer/parser.

Compatible with Python 3.11+
"""

from __future__ import annotations

from os import PathLike
from pathlib import Path
from typing import TextIO


class Scanner:
    """
    Buffered character scanner.

    Parameters
    ----------
    filename : str | Path
        ADIF filename.

    encoding : str
        File encoding.

    buffer_size : int
        Size of internal buffer.
    """

    DEFAULT_BUFFER_SIZE = 64 * 1024

    def __init__(
        self,
        filename: str | PathLike[str],
        encoding: str = "utf-8",
        buffer_size: int = DEFAULT_BUFFER_SIZE,
    ) -> None:

        self.filename = Path(filename)

        self.encoding = encoding

        self.buffer_size = buffer_size

        self.file: TextIO | None = None

        self.buffer = ""

        self.position = 0

        self.eof = False

        self.line = 1

        self.column = 0

    # ----------------------------------------------------------

    def open(self) -> None:
        """Open file."""

        self.file = self.filename.open(
            mode="r",
            encoding=self.encoding,
            errors="replace",
            newline=None,  # або просто не вказувати newline
        )

        self._fill_buffer()

    # ----------------------------------------------------------

    def close(self) -> None:
        """Close file."""

        if self.file is not None:
            self.file.close()

            self.file = None

    # ----------------------------------------------------------

    def _fill_buffer(self) -> None:
        """
        Read next block.
        """

        if self.file is None:
            raise RuntimeError("Scanner is not opened.")

        data = self.file.read(self.buffer_size)

        if not data:

            self.eof = True

            self.buffer = ""

            self.position = 0

            return

        self.buffer = data

        self.position = 0

    # ----------------------------------------------------------

    def next_char(self) -> str:
        """
        Return next character.

        Returns
        -------
        str

        Empty string if EOF.
        """

        if self.eof:
            return ""

        if self.position >= len(self.buffer):

            self._fill_buffer()

            if self.eof:
                return ""

        ch = self.buffer[self.position]

        self.position += 1

        if ch == "\n":
            self.line += 1
            self.column = 0
        else:
            self.column += 1

        return ch

    # ----------------------------------------------------------

    def peek(self) -> str:
        """
        Look ahead one character.

        Returns
        -------
        str
        """

        if self.eof:
            return ""

        if self.position >= len(self.buffer):

            self._fill_buffer()

            if self.eof:
                return ""

        return self.buffer[self.position]

    # ----------------------------------------------------------

    # ----------------------------------------------------------

    # ----------------------------------------------------------

    @property
    def location(self) -> tuple[int, int]:
        """
        Current scanner position.

        Returns
        -------
        (line, column)
        """

        return self.line, self.column

    # ----------------------------------------------------------

    def __enter__(self) -> Scanner:

        self.open()

        return self

    # ----------------------------------------------------------

    from types import TracebackType
    from typing import Any

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()
