
import csv
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(PROJECT_ROOT))

from validation.validate_csv import validate_csv

ORIGINAL_CSV = (
    PROJECT_ROOT / "data" / "original" / "practice-data.csv"
)


def test_normal_input():
    """Verify that valid practice data is accepted."""

    errors = validate_csv(ORIGINAL_CSV)

    assert errors == []


def test_missing_input(tmp_path):
    """Verify that a missing CSV file is rejected."""

    missing_file = tmp_path / "missing.csv"

    errors = validate_csv(missing_file)

    assert errors == ["Input file does not exist."]


def test_empty_input(tmp_path):
    """Verify that an empty CSV file is rejected."""

    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("", encoding="utf-8")

    errors = validate_csv(empty_file)

    assert errors == ["Input file is empty."]


def test_negative_duration(tmp_path):
    """Verify that negative duration values are rejected."""

    with ORIGINAL_CSV.open(
        "r",
        newline="",
        encoding="utf-8",
    ) as source:

        reader = csv.DictReader(source)
        records = list(reader)

    # Create a separate synthetic test dataset.
    records[0]["duration_seconds"] = "-10"

    invalid_file = tmp_path / "negative-duration.csv"

    with invalid_file.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as destination:

        writer = csv.DictWriter(
            destination,
            fieldnames=reader.fieldnames,
        )

        writer.writeheader()
        writer.writerows(records)

    errors = validate_csv(invalid_file)

    assert any(
        "Duration cannot be negative" in error
        for error in errors
    )
