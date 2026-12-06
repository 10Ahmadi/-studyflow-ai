# StudyFlow AI

A local-first study companion for students. Organize tasks, create flashcards, practise quizzes, and track your progress from a simple Python command line.

> **Project status:** Early MVP. The current version runs locally and uses no AI API. AI-assisted features are planned, not yet implemented.

## Features
- Add, list, and complete study tasks
- Create and list flashcards
- Practise a quiz using saved flashcards
- View task and flashcard progress
- Save data locally as JSON

## Requirements
- Python 3.10+
- No third-party dependencies

## Run from the repository root
```bash
python -m studyflow task add "Review binary numbers" --due 2026-12-10
python -m studyflow task list
python -m studyflow task done 1
python -m studyflow card add "What is a bit?" "The smallest unit of digital information."
python -m studyflow card list
python -m studyflow quiz --limit 5
python -m studyflow progress
```

The app stores data in `studyflow_data.json` in the current working directory. This file may contain personal study notes; do not commit it.

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Roadmap
- [x] Local task manager
- [x] Flashcards and quiz practice
- [x] Progress summary
- [ ] Spaced repetition
- [ ] Import/export
- [ ] Optional AI explanations and question generation
- [ ] Web interface

## Contributing
Bug reports and pull requests are welcome. Add tests for new behavior and never commit credentials or private study data.

## License
MIT. See [LICENSE](LICENSE).
