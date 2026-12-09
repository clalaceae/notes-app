#!/bin/bash

source .venv/bin/activate
export NOTES_APP_DB_PATH="$HOME/.local/share/notes-app-dev/notes.sqlite3"

uvicorn main:app --host 127.0.0.1 --port 8000 --reload
