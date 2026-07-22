# Asset Tracking System

A command-line Python application for maintaining equipment records across a set of rooms.

![Asset Tracking System running in the terminal](media/asset-tracking-demo.webp)

## Project overview

The system supports the full lifecycle of an asset record: create, view, update, delete, import, save and back up. Records are stored in memory while the program runs and can be persisted as CSV files.

This was the project where I began to understand why functions matter as programs grow. Separating menu handling, validation, record operations and file storage made the code easier to update, test and reason about without repeatedly changing the same logic in different places.

## Features

- Create uniquely tagged asset records.
- Validate room codes, equipment states, yes/no input and dates.
- Reject future imaging dates and notes longer than 200 characters.
- View, update and delete existing records.
- Save records to CSV or create a non-overwriting backup.
- Load existing records while skipping duplicates and invalid rows.
- Track unsaved changes and offer to save before exiting.
- Report how many imported records were loaded, duplicated or invalid.

## Running the program

The project uses only the Python standard library.

```text
python asset_tracking_system.py
```

Choose option 5 and enter `sample_assets` to load the included fictional sample records.

## Tests

Run the automated tests with:

```text
python -m unittest -v
```

The tests cover record lookup, state validation, CSV writing and handling of duplicate or invalid imported rows.

## Repository structure

- `asset_tracking_system.py` — portfolio-ready version of the application.
- `original/3364_asset_tracking_system.py` — original course submission preserved unchanged.
- `sample_assets.csv` — fictional data for trying the application.
- `test_asset_tracking_system.py` — focused standard-library tests.
- `media/` — demonstration image used in the project documentation.

## Skills demonstrated

Python functions, input validation, regular expressions, lists and dictionaries, CSV file handling, exception handling, CRUD logic and maintainable program structure.
