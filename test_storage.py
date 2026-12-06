import tempfile
import unittest
from pathlib import Path

from studyflow.storage import load_data, save_data


class StorageTests(unittest.TestCase):
    def test_missing_file_returns_empty_data(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(
                load_data(Path(folder) / "missing.json"),
                {"tasks": [], "cards": []},
            )

    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            data = {
                "tasks": [{"id": 1, "title": "Study", "due": "Friday", "done": False}],
                "cards": [{"id": 1, "question": "Q", "answer": "A"}],
            }
            save_data(data, path)
            self.assertEqual(load_data(path), data)

    def test_invalid_json_raises_value_error(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "broken.json"
            path.write_text("{broken", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_data(path)


if __name__ == "__main__":
    unittest.main()
