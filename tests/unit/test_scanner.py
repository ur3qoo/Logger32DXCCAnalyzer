"""
tests/unit/test_scanner.py

Unit tests for Scanner.
"""

from pathlib import Path

from core.scanner import Scanner


def test_open_and_close(tmp_path: Path) -> None:

    sample = tmp_path / "sample.adi"

    sample.write_text("ABC", encoding="utf-8")

    scanner = Scanner(sample)

    scanner.open()

    assert scanner.file is not None

    scanner.close()

    assert scanner.file is None


def test_next_char(tmp_path: Path) -> None:

    sample = tmp_path / "sample.adi"

    sample.write_text("ABC", encoding="utf-8")

    with Scanner(sample) as scanner:

        assert scanner.next_char() == "A"

        assert scanner.next_char() == "B"

        assert scanner.next_char() == "C"

        assert scanner.next_char() == ""


def test_peek(tmp_path: Path) -> None:

    sample = tmp_path / "sample.adi"

    sample.write_text("ABC", encoding="utf-8")

    with Scanner(sample) as scanner:

        assert scanner.peek() == "A"

        assert scanner.peek() == "A"

        assert scanner.next_char() == "A"

        assert scanner.peek() == "B"


def test_empty_file(tmp_path: Path) -> None:

    sample = tmp_path / "sample.adi"

    sample.write_text("", encoding="utf-8")

    with Scanner(sample) as scanner:

        assert scanner.next_char() == ""

        assert scanner.peek() == ""


def test_location(tmp_path: Path) -> None:

    sample = tmp_path / "sample.adi"
    sample.write_text("A\nB", encoding="utf-8")

    with Scanner(sample) as scanner:

        assert scanner.location == (1, 0)

        assert scanner.next_char() == "A"
        assert scanner.location == (1, 1)

        assert scanner.next_char() == "\n"
        assert scanner.location == (2, 0)

        assert scanner.next_char() == "B"
        assert scanner.location == (2, 1)


def test_unicode(tmp_path: Path) -> None:

    sample = tmp_path / "sample.adi"

    sample.write_text("Привіт", encoding="utf-8")

    with Scanner(sample) as scanner:

        assert scanner.next_char() == "П"

        assert scanner.peek() == "р"


def test_large_buffer(tmp_path: Path) -> None:

    sample = tmp_path / "sample.adi"

    text = "A" * 100000

    sample.write_text(text, encoding="utf-8")

    count = 0

    with Scanner(sample) as scanner:

        while scanner.next_char():

            count += 1

    assert count == 100000


def test_context_manager(tmp_path: Path) -> None:

    sample = tmp_path / "sample.adi"

    sample.write_text("ABC", encoding="utf-8")

    with Scanner(sample) as scanner:

        assert scanner.file is not None

    assert scanner.file is None
