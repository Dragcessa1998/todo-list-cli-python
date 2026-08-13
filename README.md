# Todo List CLI in Python

A standard-library command-line tool for adding, listing, deleting, saving, and loading pending tasks.

## Run the application

```bash
python3 app.py
```

The menu supports an unlimited number of tasks during one session. Tasks are shown with one-based positions and can be persisted to `todos.csv` for the next run.

## Run the tests

```bash
python3 test.py
```

The test suite covers task creation, numbered output, deletion, validation, CSV round trips (including commas in titles), missing files, and the complete CLI flow.
