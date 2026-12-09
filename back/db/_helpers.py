import os
import sqlite3
from pathlib import Path

def get_path() -> Path:
    """
    Get database filepath
    """
    override = os.environ.get("NOTES_APP_DB_PATH")

    if override:
        return Path(override).expanduser()

    xdg_data_home = os.environ.get("XDG_DATA_HOME")

    if xdg_data_home and Path(xdg_data_home).is_absolute():
        data_home = Path(xdg_data_home)
    else:
        data_home = Path.home() / ".local" / "share"

    return data_home / "notes-app" / "notes.sqlite3"

def run_sql_file(conn: sqlite3.Connection, path: Path) -> None:
    """
    Run SQL file by executing statements individually
    """
    sql = path.read_text(encoding="utf-8")
    statement = ""

    for line in sql.splitlines(keepends=True):
        statement += line

        if sqlite3.complete_statement(statement):
            conn.execute(statement)
            statement = ""

    if statement.strip():
        raise ValueError(f"Incomplete SQL statement in {path}")