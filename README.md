# DSA Unit Test

Flask web app and `unittest` suite for checking Python assignments (`bank_account`, `grader`, and seat reservation).

## Tech Stack

- Python 3.10+
- Flask 2.3.2
- `unittest` (Python standard library)

## Prerequisites & Installation

1. Install Python 3.10 or newer.
2. Install Flask:

```bash
pip install -r requirements.txt
```

## How to Run

Start the Flask server from the repository root:

```bash
python ./web/app.py
```

Open `http://localhost:5000` in your browser, upload your Python file, and select the matching test script.

To run the unit tests from the command line:

```bash
python -m unittest discover -s web/tests
```

## Project Structure

- `web/app.py`: Flask upload and test-runner server
- `web/templates/upload.html`: Upload form UI
- `web/tests/`: Test suites (`test_bank_account.py`, `test_grader.py`, `test_seat_reservation.py`)
- `web/upload/`: Sample uploaded solutions (`bank_account.py`, `grader.py`)
- `bank account manager.py`, `simple quiz grader.py`: Standalone assignment scripts
