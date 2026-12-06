# StudyFlow AI

A local-first, open-source study companion for students. Organize study tasks, create flashcards, practice quizzes, and track progress from a simple Python command line.

> **Status:** Early MVP. The current version works locally and does not require an AI API key. AI-assisted features are on the roadmap, not claimed as implemented.

## Features
- Add, list, and complete study tasks
- Create and review flashcards
- Generate a multiple-choice practice quiz from saved cards
- View a simple progress summary
- Store data locally in JSON; no account or external service required

## Requirements
- Python 3.10+
- No third-party dependencies

## Run
```bash
python -m studyflow task add "Review binary numbers" --due 2026-12-10
python -m studyflow task list
python -m studyflow task done 1
python -m studyflow card add "What is a bit?" "The smallest unit of digital information."
python -m studyflow card list
python -m studyflow quiz --limit 5
python -m studyflow progress
```

The app creates `studyflow_data.json` in the current directory. This file may contain personal notes; do not commit it.

## Test
```bash
python -m unittest discover -s tests -v
```

## Roadmap
- [x] Local task manager
- [x] Flashcards and quiz practice
- [x] Progress summary
- [ ] Spaced repetition
- [ ] Import/export study materials
- [ ] Optional AI-assisted explanations and question generation
- [ ] Web interface

## Contributing
Issues and pull requests are welcome. Please add tests for new behavior and never commit credentials or private study data.

## License
MIT. See [LICENSE](LICENSE).
