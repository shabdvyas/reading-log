# Reading Log

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Made by Shabd Vyas](https://img.shields.io/badge/Made%20by-Shabd%20Vyas-orange)

A simple command-line tool to track the books you are reading, have finished, or want to read — with ratings and reading statistics. All data is saved locally in JSON.

## Features

- Add books with title, author, page count, status (`reading`, `finished`, `want-to-read`) and an optional 1–5 rating
- List all books, optionally filtered by status
- Statistics: books finished, pages read, average rating, highest-rated book, and counts by status
- JSON persistence — your data stays on your own machine
- Built-in `--demo` mode with sample data (no setup needed)

## How to Run

```bash
python3 reading_log.py add "Atomic Habits" "James Clear" 320 --status finished --rating 5
python3 reading_log.py list
python3 reading_log.py list --status reading
python3 reading_log.py stats
python3 reading_log.py demo
```

Use `--data <file.json>` to store entries in a different file.

## Example Output

```
$ python3 reading_log.py demo
=== Reading Log demo ===
- Atomic Habits by James Clear (320 pages) [finished], rated 5/5
- Deep Work by Cal Newport (304 pages) [finished], rated 4/5
- The Alchemist by Paulo Coelho (208 pages) [reading]
- Dune by Frank Herbert (688 pages) [want-to-read]

Total books logged: 4
Finished: 2 | Currently reading: 1 | Want to read: 1
Pages read (finished books): 624
Average rating: 4.5/5
Highest rated: 'Atomic Habits' (5/5)
Books by status: {'finished': 2, 'reading': 1, 'want-to-read': 1}
```

## Author

**Shabd Vyas**
