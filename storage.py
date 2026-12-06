"""Small JSON-backed storage layer for StudyFlow AI."""
import json
from pathlib import Path

DATA_FILE = Path("studyflow_data.json")
EMPTY_DATA = {"tasks": [], "cards": []}


def load_data(path=DATA_FILE):
    path = Path(path)
    if not path.exists():
        return {"tasks": [], "cards": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        raise ValueError(f"Could not read study data at {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("Study data must be a JSON object.")
    data.setdefault("tasks", [])
    data.setdefault("cards", [])
    return data


def save_data(data, path=DATA_FILE):
    Path(path).write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\\n",
        encoding="utf-8",
    )
