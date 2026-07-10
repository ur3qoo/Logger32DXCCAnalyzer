"""
Unit tests for CharacterStream.
"""

from pathlib import Path

from core.character_stream import CharacterStream
from core.scanner import Scanner


def create_stream(
    tmp_path: Path,
    text: str,
) -> CharacterStream:
    """
    Create CharacterStream from temporary file.
    """
    sample = tmp_path / "sample.adi"

    sample.write_text(text, encoding="utf-8")

    scanner = Scanner(sample)
    scanner.open()

    return CharacterStream(scanner)


def test_peek(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "ABC")

    assert stream.peek() == "A"
    assert stream.peek() == "A"
    assert stream.read_char() == "A"


def test_next(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "ABC")

    assert stream.read_char() == "A"
    assert stream.read_char() == "B"
    assert stream.read_char() == "C"
    assert stream.read_char() == ""


def test_match_success(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "<CALL>")

    assert stream.match("<") is True

    assert stream.read_char() == "C"


def test_match_fail(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "<CALL>")

    assert stream.match(">") is False

    assert stream.read_char() == "<"


def test_expect_success(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "<CALL>")

    assert stream.expect("<") == "<"

    assert stream.read_char() == "C"


def test_expect_fail(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "<CALL>")

    import pytest

    with pytest.raises(ValueError):
        stream.expect(">")


def test_read_until(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "CALL:5>UR9QQ")

    assert stream.read_until(">") == "CALL:5"

    assert stream.peek() == ">"


def test_read_while(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "CALL123:")

    text = stream.read_while(lambda ch: ch.isalpha())

    assert text == "CALL"

    assert stream.peek() == "1"


def test_skip_whitespace(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "   \n\tCALL")

    stream.skip_whitespace()

    assert stream.peek() == "C"


def test_eof(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "")

    assert stream.eof is True


def test_iterator(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "ABC")

    result = "".join(ch for ch in stream)

    assert result == "ABC"


def test_location(tmp_path: Path) -> None:

    stream = create_stream(tmp_path, "A\nB")

    assert stream.location == (1, 0)

    stream.read_char()

    assert stream.location == (1, 1)

    stream.read_char()

    assert stream.location == (2, 0)
