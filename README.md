# SQLAlchemy 1.4 to 2.0 Upgrade Benchmark

This repository is a small, reproducible test case for upgrading a project from
SQLAlchemy 1.4 to SQLAlchemy 2.0. It uses SQLite in memory and has one test for
looking up admin users.

## Baseline

The pinned dependencies in `requirements.txt` are the source of truth. Use
Python 3.12.2, create a virtual environment, and install the requirements:

```shell
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

The test should pass with SQLAlchemy 1.4.54.

## Upgrade target

Upgrade SQLAlchemy to 2.x and run the test again. The legacy string passed to
`Session.execute()` in `database.py` is not accepted by SQLAlchemy 2.x; use a
SQLAlchemy `text()` construct or an equivalent 2.x-compatible query. The
`declarative_base` import also uses the legacy 1.x location.
