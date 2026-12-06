"""Command-line interface for StudyFlow AI."""
import argparse
import random

from .storage import load_data, save_data


def build_parser():
    parser = argparse.ArgumentParser(
        prog="studyflow", description="A simple local study companion."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    task = sub.add_parser("task", help="Manage study tasks")
    task_sub = task.add_subparsers(dest="action", required=True)
    add_task = task_sub.add_parser("add", help="Add a task")
    add_task.add_argument("title")
    add_task.add_argument("--due", default="Not set")
    task_sub.add_parser("list", help="List tasks")
    done_task = task_sub.add_parser("done", help="Complete a task")
    done_task.add_argument("id", type=int)

    card = sub.add_parser("card", help="Manage flashcards")
    card_sub = card.add_subparsers(dest="action", required=True)
    add_card = card_sub.add_parser("add", help="Add a flashcard")
    add_card.add_argument("question")
    add_card.add_argument("answer")
    card_sub.add_parser("list", help="List flashcards")

    quiz = sub.add_parser("quiz", help="Practise saved flashcards")
    quiz.add_argument("--limit", type=int, default=5)
    sub.add_parser("progress", help="Show study progress")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    data = load_data()

    if args.command == "task" and args.action == "add":
        item = {
            "id": max((x["id"] for x in data["tasks"]), default=0) + 1,
            "title": args.title,
            "due": args.due,
            "done": False,
        }
        data["tasks"].append(item)
        save_data(data)
        print(f"Added task #{item['id']}: {item['title']}")

    elif args.command == "task" and args.action == "list":
        if not data["tasks"]:
            print("No tasks yet. Add one with: python -m studyflow task add \"Your task\"")
        for item in data["tasks"]:
            status = "x" if item["done"] else " "
            print(f"[{status}] #{item['id']} {item['title']} (due: {item['due']})")

    elif args.command == "task" and args.action == "done":
        item = next((x for x in data["tasks"] if x["id"] == args.id), None)
        if item is None:
            print(f"Task #{args.id} was not found.")
            return
        item["done"] = True
        save_data(data)
        print(f"Completed task #{args.id}.")

    elif args.command == "card" and args.action == "add":
        item = {
            "id": max((x["id"] for x in data["cards"]), default=0) + 1,
            "question": args.question,
            "answer": args.answer,
        }
        data["cards"].append(item)
        save_data(data)
        print(f"Saved flashcard #{item['id']}.")

    elif args.command == "card" and args.action == "list":
        if not data["cards"]:
            print("No flashcards yet.")
        for item in data["cards"]:
            print(f"#{item['id']} Q: {item['question']}\n   A: {item['answer']}")

    elif args.command == "quiz":
        if args.limit < 1:
            print("Quiz limit must be at least 1.")
            return
        cards = data["cards"][:]
        if not cards:
            print("Add flashcards first with: python -m studyflow card add \"Question\" \"Answer\"")
            return
        random.shuffle(cards)
        score = 0
        selected = cards[:args.limit]
        for number, card in enumerate(selected, 1):
            print(f"\n{number}. {card['question']}")
            answer = input("Your answer: ").strip()
            if answer.casefold() == card["answer"].strip().casefold():
                print("Correct!")
                score += 1
            else:
                print(f"Answer: {card['answer']}")
        print(f"\nScore: {score}/{len(selected)}")

    elif args.command == "progress":
        total = len(data["tasks"])
        done = sum(bool(x["done"]) for x in data["tasks"])
        cards = len(data["cards"])
        percent = round(done / total * 100) if total else 0
        print("StudyFlow Progress")
        print(f"Tasks completed: {done}/{total} ({percent}%)")
        print(f"Flashcards created: {cards}")
