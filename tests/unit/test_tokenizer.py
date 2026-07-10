"""
tests/unit/test_tokenizer.py

Unit tests for ADIF Tokenizer.
"""

from pathlib import Path

from core.character_stream import CharacterStream
from core.scanner import Scanner
from core.token_type import TokenType
from core.tokenizer import Tokenizer

# ---------------------------------------------------------------------


def create_tokenizer(tmp_path: Path, text: str) -> Tokenizer:
    filename = tmp_path / "sample.adi"

    filename.write_text(text, encoding="utf-8")

    scanner = Scanner(filename)
    scanner.open()  # <-- ОБОВ'ЯЗКОВО

    stream = CharacterStream(scanner)

    return Tokenizer(stream)


# ---------------------------------------------------------------------


def test_eof(tmp_path: Path) -> None:

    tokenizer = create_tokenizer(tmp_path, "")

    token = tokenizer.next_token()

    assert token.type is TokenType.EOF


# ---------------------------------------------------------------------


def test_eoh(tmp_path: Path) -> None:

    tokenizer = create_tokenizer(tmp_path, "<EOH>")

    token = tokenizer.next_token()

    assert token.type is TokenType.EOH


# ---------------------------------------------------------------------


def test_eor(tmp_path: Path) -> None:

    tokenizer = create_tokenizer(tmp_path, "<EOR>")

    token = tokenizer.next_token()

    assert token.type is TokenType.EOR


# ---------------------------------------------------------------------


def test_call_field(tmp_path: Path) -> None:

    tokenizer = create_tokenizer(
        tmp_path,
        "<CALL:5>UR9QQ",
    )

    token = tokenizer.next_token()

    assert token.type is TokenType.FIELD

    assert token.name == "CALL"

    assert token.value == "UR9QQ"

    assert token.length == 5

    assert token.data_type is None


# ---------------------------------------------------------------------


def test_mode_field(tmp_path: Path) -> None:

    tokenizer = create_tokenizer(
        tmp_path,
        "<MODE:2>CW",
    )

    token = tokenizer.next_token()

    assert token.type is TokenType.FIELD

    assert token.name == "MODE"

    assert token.value == "CW"

    assert token.length == 2


# ---------------------------------------------------------------------


def test_dxcc_numeric(tmp_path: Path) -> None:

    tokenizer = create_tokenizer(
        tmp_path,
        "<DXCC:3:N>291",
    )

    token = tokenizer.next_token()

    assert token.type is TokenType.FIELD

    assert token.name == "DXCC"

    assert token.value == "291"

    assert token.length == 3

    assert token.data_type == "N"
