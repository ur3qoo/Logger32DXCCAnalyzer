"""
tests/unit/test_adif_reader.py

Unit tests for AdifReader.
"""

from pathlib import Path

from reader.adif_reader import AdifReader


def create_reader(
    tmp_path: Path,
    text: str,
) -> AdifReader:
    """
    Create reader for temporary ADIF file.
    """

    filename = tmp_path / "test.adi"

    filename.write_text(
        text,
        encoding="utf-8",
    )

    return AdifReader(filename)


# ----------------------------------------------------------------------


def test_empty_file(tmp_path: Path) -> None:

    reader = create_reader(
        tmp_path,
        "",
    )

    assert reader.read() is None

    reader.close()


# ----------------------------------------------------------------------


def test_header_only(tmp_path: Path) -> None:

    reader = create_reader(
        tmp_path,
        "<EOH>",
    )

    assert reader.read() is None

    reader.close()


# ----------------------------------------------------------------------


def test_single_record(tmp_path: Path) -> None:

    reader = create_reader(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA" "<MODE:2>CW" "<EOR>",
    )

    record = reader.read()

    assert record is not None

    assert record["CALL"] == "UR5AA"

    assert record["MODE"] == "CW"

    assert reader.read() is None

    reader.close()


# ----------------------------------------------------------------------


def test_multiple_records(tmp_path: Path) -> None:

    reader = create_reader(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA<EOR>" "<CALL:5>UT1ZZ<EOR>",
    )

    first = reader.read()

    assert first is not None

    assert first["CALL"] == "UR5AA"

    second = reader.read()

    assert second is not None

    assert second["CALL"] == "UT1ZZ"

    assert reader.read() is None

    reader.close()


# ----------------------------------------------------------------------


def test_read_all(tmp_path: Path) -> None:

    reader = create_reader(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA<EOR>" "<CALL:5>UT1ZZ<EOR>",
    )

    records = reader.read_all()

    assert len(records) == 2

    assert records[0]["CALL"] == "UR5AA"

    assert records[1]["CALL"] == "UT1ZZ"

    reader.close()


# ----------------------------------------------------------------------


def test_last_record_without_eor(tmp_path: Path) -> None:

    reader = create_reader(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA",
    )

    record = reader.read()

    assert record is not None

    assert record["CALL"] == "UR5AA"

    assert reader.read() is None

    reader.close()


# ----------------------------------------------------------------------


def test_iterator(tmp_path: Path) -> None:

    reader = create_reader(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA<EOR>" "<CALL:5>UT1ZZ<EOR>",
    )

    calls = [record["CALL"] for record in reader]

    assert calls == [
        "UR5AA",
        "UT1ZZ",
    ]

    reader.close()


# ----------------------------------------------------------------------


def test_context_manager(tmp_path: Path) -> None:

    with create_reader(
        tmp_path,
        "<EOH>" "<CALL:5>UR5AA<EOR>",
    ) as reader:

        record = reader.read()

        assert record is not None

        assert record["CALL"] == "UR5AA"


# ----------------------------------------------------------------------


def test_is_open(tmp_path: Path) -> None:

    reader = create_reader(
        tmp_path,
        "<EOH>",
    )

    assert not reader.is_open

    reader.open()

    assert reader.is_open

    reader.close()

    assert not reader.is_open


# ----------------------------------------------------------------------


def test_filename(tmp_path: Path) -> None:

    filename = tmp_path / "sample.adi"

    filename.write_text(
        "<EOH>",
        encoding="utf-8",
    )

    reader = AdifReader(filename)

    assert reader.filename == filename
