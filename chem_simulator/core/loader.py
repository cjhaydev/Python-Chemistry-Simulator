"""Loads the periodic table database and exposes it as a symbol-keyed dict."""

import json
import os

# Resolve the JSON path relative to this file, not the current working
# directory, so the program works no matter where it's launched from.
_DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "UpdatedPeriodicTable_UPDATED.json",
)


def load_elements(path: str = _DATA_PATH) -> dict:
    """Load the periodic table JSON and return a dict keyed by element symbol.

    Returns an empty dict (with a printed warning) if the file is missing
    or malformed, so the rest of the program can degrade gracefully instead
    of crashing on import.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return {el["symbol"]: el for el in data["elements"]}
    except FileNotFoundError:
        print(f"Error: JSON file not found at {path}!")
        return {}
    except (json.JSONDecodeError, KeyError) as exc:
        print(f"Error: JSON file is malformed ({exc})")
        return {}


elements = load_elements()
