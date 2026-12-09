import sqlite3 as _sql3
from pathlib import Path as _Path
from ._helpers import *

"""
Perform actions on database runtime. Migrate when ran as file.
"""

__SQL_DIR = _Path(__file__).resolve().parent / "sql"

_MIGRATIONS = [
    __SQL_DIR / "01_initial.sql",
]

def connect(ac: bool = True) -> _sql3.Connection:
    """
    Create Connection to database
    """
    path = get_path()

    # create parent dir if nonexistent
    path.parent.mkdir(parents=True, exist_ok=True)

    conn = _sql3.connect(path)
    conn.row_factory = _sql3.Row

    # enable relationship checks on connection
    conn.execute("PRAGMA foreign_keys = ON")

    conn.autocommit = ac

    return conn

def migrate() -> None:
    """
    Migrate database
    """
    conn = connect(ac = False)

    try:
        # acquire write before ver check
        # conn.execute("BEGIN IMMEDIATE")

        ver = conn.execute("PRAGMA user_version").fetchone()[0]

        if ver > len(_MIGRATIONS):
            raise RuntimeError("outdated migrations")

        for index in range(ver, len(_MIGRATIONS)):
            run_sql_file(conn, _MIGRATIONS[index])

            # The value comes from our migration list, not user input.
            conn.execute(f"PRAGMA user_version = {index + 1}")

        conn.commit()

    except Exception as e:
        conn.rollback()
        raise

    finally:
        conn.close()

if __name__ == "__main__":
    migrate()
    print("Database migrations complete.")
