"""JSON-backed storage helpers for StudyFlow AI."""
import json
from pathlib import Path

DATA_FILE = Path("studyflow_data.json")


def load_data(path=DATA_FILE):
    """Load saved data, returning an empty structure for a new installation."""
    path = Path(path)
    if not path.exists():
        return {"tasks": [], "cards": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        raise ValueError(f"Could not read study data at {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("Study data must be a JSON object.")
    tasks = data.setdefault("tasks", [])
    cards = data.setdefault("cards", [])
    if not isinstance(tasks, list) or not isinstance(cards, list):
        raise ValueError("The 'tasks' and 'cards' values must be lists.")
    return data


def save_data(data, path=DATA_FILE):
    """Save study data as readable UTF-8 JSON."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary.")
    Path(path).write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
