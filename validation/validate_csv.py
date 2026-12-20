
import argparse
import csv
import sys
from pathlib import Path

EXPECTED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]

EXPECTED_RECORDS = 24


def validate_csv(file_path):
    errors = []
    path = Path(file_path)

    if not path.exists():
        return ["Input file does not exist."]

    if path.stat().st_size == 0:
        return ["Input file is empty."]

    try:
        with path.open(
            "r",
            newline="",
            encoding="utf-8-sig",
        ) as file:

            reader = csv.DictReader(file)

            if reader.fieldnames != EXPECTED_COLUMNS:
                return [
                    (
                        f"Invalid columns. Expected: {EXPECTED_COLUMNS}. "
                        f"Observed: {reader.fieldnames}."
                    )
                ]

            records = list(reader)

    except (OSError, UnicodeDecodeError, csv.Error) as error:
        return [f"Unable to read CSV: {error}"]

    if len(records) != EXPECTED_RECORDS:
        errors.append(
            f"Expected {EXPECTED_RECORDS} records, "
            f"but found {len(records)}."
        )

    seen_ids = set()

    for row_number, row in enumerate(records, start=2):

        for column in EXPECTED_COLUMNS:
            value = row[column]

            if value is None or not value.strip():
                errors.append(
                    f"Row {row_number}: Missing value in {column}."
                )

        run_id = row["run_id"]

        if run_id:
            if run_id in seen_ids:
                errors.append(
                    f"Row {row_number}: Duplicate run_id {run_id}."
                )

            seen_ids.add(run_id)

        duration = row["duration_seconds"]

        if duration and duration.strip():
            try:
                duration_value = int(duration)

                if duration_value < 0:
                    errors.append(
                        f"Row {row_number}: Duration cannot be negative."
                    )

            except ValueError:
                errors.append(
                    f"Row {row_number}: duration_seconds "
                    "must be an integer."
                )

    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Validate synthetic practice CSV data."
    )

    parser.add_argument(
        "file",
        help="Path to the CSV input file.",
    )

    args = parser.parse_args()

    errors = validate_csv(args.file)

    if errors:
        print("VALIDATION FAILED")

        for error in errors:
            print(f"ERROR: {error}")

        return 1

    print("VALIDATION SUCCESSFUL")
    print(f"Validated {EXPECTED_RECORDS} records.")
    print(f"Required columns: {len(EXPECTED_COLUMNS)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
