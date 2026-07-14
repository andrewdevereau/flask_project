import pytest
from pathlib import Path
from typing import Dict, List

from GnomadConstraint2.constraint_app import models


# -------------------------------------------------------------------
# parse_line tests
# -------------------------------------------------------------------

def test_parse_line_valid() -> None:
    """Test parsing a valid CSV line."""
    line = "GENE1,TX1,1.23,0.45\n"

    result = models.parse_line(line)

    assert result == {
        "gene": "GENE1",
        "transcript": "TX1",
        "mis_z": "1.23",
        "loeuf": "0.45",
    }


def test_parse_line_empty() -> None:
    """Empty line should return None."""
    assert models.parse_line("\n") is None


def test_parse_line_invalid_format() -> None:
    """Invalid line should raise ValueError."""
    bad_line = "GENE1,TX1,1.23\n"

    with pytest.raises(ValueError):
        models.parse_line(bad_line)


# -------------------------------------------------------------------
# read_file tests
# -------------------------------------------------------------------

def test_read_file_happy(tmp_path: Path) -> None:
    """Test reading a valid CSV file."""
    file = tmp_path / "test.csv"

    file.write_text(
        "GENE1,TX1,1.1,0.2\n"
        "GENE2,TX2,2.2,0.3\n"
    )

    result = models.read_file(file)

    assert isinstance(result, list)
    assert len(result) == 2
    assert result[0]["gene"] == "GENE1"
    assert result[1]["gene"] == "GENE2"


def test_read_file_skips_invalid_lines(tmp_path: Path) -> None:
    """Malformed lines should be skipped."""
    file = tmp_path / "test.csv"

    file.write_text(
        "GENE1,TX1,1.1,0.2\n"
        "BADLINE\n"
        "GENE2,TX2,2.2,0.3\n"
    )

    result = models.read_file(file)

    assert len(result) == 2


def test_read_file_all_invalid(tmp_path: Path) -> None:
    """A file containing only invalid lines should raise ValueError."""
    file = tmp_path / "test.csv"

    file.write_text(
        "BADLINE\n"
        "BADLINE2\n"
    )

    with pytest.raises(ValueError):
        models.read_file(file)


def test_read_file_missing_file(tmp_path: Path) -> None:
    """Reading a non-existent file should raise an exception."""
    file = tmp_path / "does_not_exist.csv"

    with pytest.raises(Exception):
        models.read_file(file)


# -------------------------------------------------------------------
# find_gene tests
# -------------------------------------------------------------------

def test_find_gene_found() -> None:
    """Searching for an existing gene should return its record."""
    data: List[Dict[str, str]] = [
        {
            "gene": "A",
            "transcript": "t1",
            "mis_z": "1",
            "loeuf": "0.1",
        },
        {
            "gene": "B",
            "transcript": "t2",
            "mis_z": "2",
            "loeuf": "0.2",
        },
    ]

    result = models.find_gene("B", data)

    assert result is not None
    assert result["gene"] == "B"


def test_find_gene_not_found() -> None:
    """Searching for a missing gene should return None."""
    data: List[Dict[str, str]] = [
        {
            "gene": "A",
            "transcript": "t1",
            "mis_z": "1",
            "loeuf": "0.1",
        },
    ]

    result = models.find_gene("Z", data)

    assert result is None


def test_find_gene_empty_data() -> None:
    """Searching an empty dataset should return None."""
    assert models.find_gene("A", []) is None


def test_find_gene_case_sensitive() -> None:
    """Gene searches should be case-sensitive."""
    data = [
        {
            "gene": "GENE1",
            "transcript": "t",
            "mis_z": "1",
            "loeuf": "0.1",
        }
    ]

    assert models.find_gene("gene1", data) is None
