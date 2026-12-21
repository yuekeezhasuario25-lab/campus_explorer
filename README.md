
# Campus Explorer
A simple command-line tool that fetches campus/user records from a public API,
lets you search by **name** and/or **city**, displays the matches in a table,
and optionally exports the results to a JSON file.

## Features
- Fetches user records from `https://jsonplaceholder.typicode.com/users`
- Normalizes each record so `city` and `company` are always present (falls back to `"Unknown"`)
- Search by name only, city only, or both at once (name and city filters are applied
  independently, so when both are given a result must match **both**)
- Re-prompts up to 3 times if both search fields are left blank, then exits automatically
- Displays results in a clean tabular format in the terminal
- Optional export of results to `output/results.json`
- Unit tested with `pytest`

## Project Structure

```text
campus_explorer/
├── main.py          # Entry point: menu loop, display, export
├── api_client.py    # Fetches raw user records from the API
├── services.py      # Normalizing + filtering (by name / by city / both)
├── storage.py       # Saves results to a JSON file
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.10+ (uses `match`/structural typing features such as `list[dict] | None`)
- Internet connection (to reach the JSONPlaceholder API)

## 1. Setting Up a Virtual Environment
It's recommended to run this project inside a virtual environment so its
dependencies don't clash with anything else on your machine.

### Windows

```bash
> python -m venv venv
> venv\Scripts\activate
```

Once activated, your terminal prompt should show `(venv)` at the start of the line.
To leave the virtual environment later, just run:

```bash
deactivate
```

## 2. Installing Dependencies

With the virtual environment active, install the required packages:
```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` yet, create one with:

```
requests
pytest
```

## 3. Running the Program

**ganito po mag-run ng code:**

```bash
python main.py
```

A terminal will appear and prompt you to type your search:

```
=== CAMPUS INFORMATION EXPLORER ===
Please enter name (or leave blank):
Please enter city (or leave blank):
```

- Leave **name** blank and fill in **city** → returns everyone in that city.
- Leave **city** blank and fill in **name** → returns everyone matching that name.
- Fill in **both** → returns only users that match **both** the name and the city (crosscheck, not an either/or match).
- Leave **both** blank → you'll be asked again, up to 3 total attempts, after which the program exits automatically.

After the results are shown, you'll be asked if you'd like to export them to
`output/results.json`, and then whether you'd like to search again.

## 4. Running Tests with Pytest

Tests are run with `pytest`. From the project root (with your virtual
environment still active), run:

```bash
python -m pytest -v
```

- Pytest automatically discovers any file named `test_*.py` or `*_test.py`
  in the project and runs every function inside it that starts with `test_`.

### Useful pytest options

| Command | What it does |
|---|---|
| `python -m pytest` | Run all tests (quiet summary) |
| `python -m pytest -v` | Run all tests with verbose output |
| `python -m pytest test_services.py` | Run only the tests in one file |
| `python -m pytest -k "city"` | Run only tests whose name contains "city" |
| `python -m pytest --maxfail=1` | Stop after the first failing test |

## Notes

- If the API is unreachable or returns invalid data, the program will print an
  error message (e.g. `Error! Could not retrieve records: ...`) and exit gracefully
  instead of crashing.
- Exported files are saved under the `output/` folder, which is created
  automatically if it doesn't already exist.
