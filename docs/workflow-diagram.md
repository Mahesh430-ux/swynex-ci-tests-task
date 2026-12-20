# CSV Validation and CI Workflow

## 1. Workflow Diagram

```text
Original CSV Dataset
        |
        v
Create Working Copy
        |
        v
Python CSV Validator
        |
        v
Data Quality Checks
        |
        v
Validation Result
     /       \
   PASS      FAIL
    |          |
    v          v
Pytest      Report Errors
    |
    v
Ruff Lint Checks
    |
    v
GitHub Actions CI
    |
    v
CI Success or Failure
```

## 2. Workflow Explanation

1. The original synthetic CSV dataset is stored in `data/original/`.
2. A working copy is stored in `data/working/`.
3. The Python validator checks the working CSV file.
4. The validator checks file existence, required columns, record count, missing values, duplicate IDs, and duration constraints.
5. Pytest executes automated tests for valid and invalid input scenarios.
6. Ruff checks Python source files for linting issues.
7. GitHub Actions automatically runs the CI workflow on pushes and pull requests targeting the `main` branch.

## 3. Data Validation Checks

- Input file must exist.
- Input file must not be empty.
- Required columns must match the expected schema.
- Dataset must contain exactly 24 records.
- Missing or blank values are not allowed.
- Duplicate `run_id` values are not allowed.
- `duration_seconds` must be a nonnegative integer.

## 4. CI Quality Gates

The GitHub Actions workflow performs two quality checks:

1. Ruff lint check.
2. Pytest automated test execution.

Both checks must pass for the CI pipeline to succeed.
