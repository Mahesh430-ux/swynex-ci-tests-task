# Swynex CI Tests Assignment

## 1. Project Overview

This project implements an automated CSV validation system with Continuous Integration (CI).

The objective is to validate synthetic practice data, identify invalid records, execute automated tests, and use GitHub Actions to enforce linting and testing checks.

## 2. Technology Stack

- Python 3.12
- CSV module
- Pytest
- Ruff
- Git
- GitHub Actions

## 3. Dataset Information

The project uses synthetic CSV data containing 24 records and five columns.

| Column | Description |
|---|---|
| run_id | Unique execution identifier |
| stage | Pipeline stage |
| status | Execution status |
| duration_seconds | Execution duration in seconds |
| version | Version information |

The original dataset is preserved in `data/original/`.

A working copy is stored in `data/working/`. No transformation was required because the working copy passed validation.

## 4. Validation Rules

The Python validator checks:

1. Input file existence.
2. Input file is not empty.
3. Exact expected column names.
4. Exactly 24 records.
5. No missing or blank values.
6. No duplicate run_id values.
7. duration_seconds must be a nonnegative integer.

Invalid data produces an error and a nonzero exit code.

## 5. Project Structure

```text
swynex-ci-tests-task/
├── .github/workflows/ci.yml
├── data/
│   ├── original/practice-data.csv
│   └── working/validated-data.csv
├── docs/workflow-diagram.md
├── evidence/
├── tests/test_validation.py
├── validation/
│   ├── validate_csv.py
│   ├── validation-template.csv
│   └── validation-results.csv
├── requirements.txt
└── README.md
```

## 6. Setup Instructions

Clone the repository:

```bash
git clone https://github.com/Mahesh430-ux/swynex-ci-tests-task.git
cd swynex-ci-tests-task
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 7. Run CSV Validation

```bash
python validation/validate_csv.py data/working/validated-data.csv
```

## 8. Run Automated Tests

```bash
pytest -v
```

## 9. Run Lint Checks

```bash
ruff check validation tests
```

## 10. Continuous Integration

GitHub Actions automatically executes the CI workflow on pushes and pull requests targeting the main branch.

The pipeline performs:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation.
4. Ruff lint checks.
5. Pytest execution.

Both linting and testing must pass for the CI job to succeed.

## 11. Validation Evidence

The `evidence/` directory contains terminal logs for:

- T01: Valid input.
- T02: Missing input.
- T02: Empty input.
- T03: Negative duration constraint violation.

Detailed results are recorded in `validation/validation-results.csv`.

## 12. Assumptions and Limitations

- The dataset is synthetic practice data.
- The validator expects exactly 24 records.
- Duration values must be whole, nonnegative integers.
- The working dataset remains unchanged because it passed validation.
- This project demonstrates local CSV validation and automated CI checks. It does not deploy an application.
