"""
io/adif_reader.py

High-level ADIF reader.

Provides a convenient interface for reading ADIF records.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations

from os import PathLike

from core.character_stream import CharacterStream
from core.parser import Parser
from core.scanner import Scanner
from core.tokenizer import Tokenizer
from models.adif_record import AdifRecord


class AdifReader:
    """
    High-level ADIF reader.

    Internally builds the following pipeline:

        Scanner
            ↓
        CharacterStream
            ↓
        Tokenizer
            ↓
        Parser

    Parameters
    ----------
    filename : str | PathLike[str]
        ADIF file name.
    """

    # ------------------------------------------------------------------

    def __init__(
        self,
        filename: str | PathLike[str],
    ) -> None:

        self._filename = filename

        self._scanner: Scanner | None = None

        self._stream: CharacterStream | None = None

        self._tokenizer: Tokenizer | None = None

        self._parser: Parser | None = None

    # ------------------------------------------------------------------

    @property
    def filename(self) -> str | PathLike[str]:
        """
        ADIF file name.
        """

        return self._filename

    # ------------------------------------------------------------------

    @property
    def is_open(self) -> bool:
        """
        Return True if the reader is open.
        """

        return self._scanner is not None

    # ------------------------------------------------------------------

    def open(self) -> None:
        """
        Open ADIF file and build parsing pipeline.
        """

        if self.is_open:
            return

        scanner = Scanner(self._filename)

        scanner.open()

        stream = CharacterStream(scanner)

        tokenizer = Tokenizer(stream)

        parser = Parser(tokenizer)

        self._scanner = scanner
        self._stream = stream
        self._tokenizer = tokenizer
        self._parser = parser

    # ------------------------------------------------------------------

    def read(self) -> AdifRecord | None:
        """
        Read next ADIF record.

        Returns
        -------
        AdifRecord | None
            Next record or None if end of file is reached.
        """

        return self._require_parser().next_record()

    # ------------------------------------------------------------------

    def read_all(self) -> list[AdifRecord]:
        """
        Read all records from the ADIF file.

        Returns
        -------
        list[AdifRecord]
            List of parsed ADIF records.
        """

        records: list[AdifRecord] = []

        while True:

            record = self.read()

            if record is None:
                break

            records.append(record)

        return records

    # ------------------------------------------------------------------

    def close(self) -> None:
        """
        Close the reader.
        """

        if self._scanner is not None:
            self._scanner.close()

        self._parser = None
        self._tokenizer = None
        self._stream = None
        self._scanner = None

    # ------------------------------------------------------------------

    def _require_parser(self) -> Parser:
        """
        Return initialized parser.

        Returns
        -------
        Parser
            Active parser instance.
        """

        if not self.is_open:
            self.open()

        assert self._parser is not None

        return self._parser

    # ------------------------------------------------------------------

    def __enter__(self) -> AdifReader:
        """
        Enter context manager.
        """

        self.open()

        return self

    # ------------------------------------------------------------------

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: object | None,
    ) -> None:
        """
        Exit context manager.
        """

        self.close()

    # ------------------------------------------------------------------

    def __iter__(self) -> AdifReader:
        """
        Return iterator.
        """

        return self

    # ------------------------------------------------------------------

    def __next__(self) -> AdifRecord:
        """
        Return next ADIF record.
        """

        record = self._require_parser().next_record()

        if record is None:
            raise StopIteration

        return record
