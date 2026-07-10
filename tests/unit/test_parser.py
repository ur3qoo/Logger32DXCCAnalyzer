"""
tests/unit/test_parser.py

Unit tests for ADIF Parser.
"""

from pathlib import Path

from core.character_stream import CharacterStream
from core.parser import Parser
from core.scanner import Scanner
from core.tokenizer import Tokenizer

# ---------------------------------------------------------------------


def create_parser(tmp_path: Path, text: str) -> Parser:
    """
    Create parser from ADIF text.
    """

    filename = tmp_path / "sample.adi"

    filename.write_text(text, encoding="utf-8")

    scanner = Scanner(filename)
    scanner.open()

    stream = CharacterStream(scanner)

    tokenizer = Tokenizer(stream)

    return Parser(tokenizer)


# ---------------------------------------------------------------------


def test_empty_file(tmp_path: Path) -> None:

    parser = create_parser(tmp_path, "")

    assert parser.next_record() is None


# ---------------------------------------------------------------------


def test_header_only(tmp_path: Path) -> None:

    parser = create_parser(
        tmp_path,
        "<EOH>",
    )

    assert parser.next_record() is None


# ---------------------------------------------------------------------


def test_single_record(tmp_path: Path) -> None:

    parser = create_parser(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA" "<EOR>",
    )

    record = parser.next_record()

    assert record is not None

    assert record["CALL"] == "UR5AA"

    assert parser.next_record() is None


# ---------------------------------------------------------------------


def test_multiple_records(tmp_path: Path) -> None:

    parser = create_parser(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA<EOR>" "<CALL:5>UT1ZZ<EOR>",
    )

    first = parser.next_record()

    assert first is not None
    assert first["CALL"] == "UR5AA"

    second = parser.next_record()

    assert second is not None
    assert second["CALL"] == "UT1ZZ"

    assert parser.next_record() is None


# ---------------------------------------------------------------------


def test_last_record_without_eor(tmp_path: Path) -> None:

    parser = create_parser(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA",
    )

    record = parser.next_record()

    assert record is not None
    assert record["CALL"] == "UR5AA"

    assert parser.next_record() is None


# ---------------------------------------------------------------------


def test_iterator(tmp_path: Path) -> None:

    parser = create_parser(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA<EOR>" "<CALL:5>UT1ZZ<EOR>",
    )

    calls = [record["CALL"] for record in parser]

    assert calls == [
        "UR5AA",
        "UT1ZZ",
    ]


# ---------------------------------------------------------------------


def test_stop_iteration(tmp_path: Path) -> None:

    parser = create_parser(
        tmp_path,
        "<EOH>",
    )

    iterator = iter(parser)

    import pytest

    with pytest.raises(StopIteration):
        next(iterator)


# ---------------------------------------------------------------------


def test_duplicate_fields(tmp_path: Path) -> None:

    parser = create_parser(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA" "<CALL:5>UT1ZZ" "<EOR>",
    )

    record = parser.next_record()

    assert record is not None

    #
    # Last value wins.
    #

    assert record["CALL"] == "UT1ZZ"


# ---------------------------------------------------------------------


def test_empty_field(tmp_path: Path) -> None:

    parser = create_parser(
        tmp_path,
        "<EOH>" "<COMMENT:0>" "<EOR>",
    )

    record = parser.next_record()

    assert record is not None

    assert record["COMMENT"] == ""


# ---------------------------------------------------------------------


def test_parser_error(tmp_path: Path) -> None:

    import pytest

    from core.exceptions import ParserError

    parser = create_parser(
        tmp_path,
        "<EOH>" "<EOR>",
    )

    with pytest.raises(ParserError):
        parser.next_record()
