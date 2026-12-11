#!/usr/bin/env python3
"""Reading Log - track books you are reading, finished, or want to read.

Data is stored as JSON in reading_data.json (or the path given with --data).
"""
import argparse
import json
import os
import statistics
import tempfile
from collections import Counter
from datetime import date

DEFAULT_DATA = "reading_data.json"
STATUSES = ("reading", "finished", "want-to-read")


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, books):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=2)


def add_book(path, title, author, pages, status, rating):
    books = load(path)
    books.append({
        "title": title,
        "author": author,
        "pages": pages,
        "status": status,
        "rating": rating,
        "added": date.today().isoformat(),
    })
    save(path, books)
    print(f"Added '{title}' by {author} ({pages} pages, {status}).")


def show_list(path, status=None):
    books = load(path)
    if status:
        books = [b for b in books if b["status"] == status]
    if not books:
        print("No books found. Use 'add' to log your first book.")
        return
    for b in books:
        rating = f", rated {b['rating']}/5" if b.get("rating") else ""
        print(f"- {b['title']} by {b['author']} ({b['pages']} pages) [{b['status']}]{rating}")


def show_stats(books):
    if not books:
        print("No books logged yet.")
        return
    finished = [b for b in books if b["status"] == "finished"]
    reading = [b for b in books if b["status"] == "reading"]
    ratings = [b["rating"] for b in finished if b.get("rating")]
    print(f"Total books logged: {len(books)}")
    print(f"Finished: {len(finished)} | Currently reading: {len(reading)} | Want to read: {len(books) - len(finished) - len(reading)}")
    print(f"Pages read (finished books): {sum(b['pages'] for b in finished)}")
    if ratings:
        print(f"Average rating: {statistics.mean(ratings):.1f}/5")
        best = max(finished, key=lambda b: b.get("rating") or 0)
        print(f"Highest rated: '{best['title']}' ({best['rating']}/5)")
    print("Books by status:", dict(Counter(b["status"] for b in books)))


def demo():
    sample = [
        {"title": "Atomic Habits", "author": "James Clear", "pages": 320, "status": "finished", "rating": 5, "added": "2026-11-20"},
        {"title": "Deep Work", "author": "Cal Newport", "pages": 304, "status": "finished", "rating": 4, "added": "2026-11-28"},
        {"title": "The Alchemist", "author": "Paulo Coelho", "pages": 208, "status": "reading", "rating": None, "added": "2026-12-03"},
        {"title": "Dune", "author": "Frank Herbert", "pages": 688, "status": "want-to-read", "rating": None, "added": "2026-12-05"},
    ]
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "reading_data.json")
        save(path, sample)
        print("=== Reading Log demo ===")
        show_list(path)
        print()
        show_stats(load(path))


def main():
    parser = argparse.ArgumentParser(description="Reading Log - track your books.")
    parser.add_argument("--data", default=DEFAULT_DATA, help="Path to the JSON data file")
    sub = parser.add_subparsers(dest="command")
    p_add = sub.add_parser("add", help="Add a book")
    p_add.add_argument("title", help="Book title")
    p_add.add_argument("author", help="Book author")
    p_add.add_argument("pages", type=int, help="Number of pages")
    p_add.add_argument("--status", default="reading", choices=STATUSES, help="Reading status")
    p_add.add_argument("--rating", type=int, choices=range(1, 6), default=None, help="Rating 1-5 (for finished books)")
    p_list = sub.add_parser("list", help="List logged books")
    p_list.add_argument("--status", choices=STATUSES, default=None, help="Filter by status")
    sub.add_parser("stats", help="Show reading statistics")
    sub.add_parser("demo", help="Run a demo with sample data")
    args = parser.parse_args()
    if args.command == "add":
        if args.pages <= 0:
            parser.error("Pages must be a positive number.")
        add_book(args.data, args.title, args.author, args.pages, args.status, args.rating)
    elif args.command == "list":
        show_list(args.data, args.status)
    elif args.command == "stats":
        show_stats(load(args.data))
    elif args.command == "demo":
        demo()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
