# Library Management System

A simple command-line library management system built in Python, using OOP concepts and SQLite for storage.

## What it does

- Add books (with copies) to the library
- Register members
- Issue books to members (tracks due dates)
- Return books (auto-calculates late fine at Rs.5/day)
- Search books by title, author, or ISBN
- View all books / all members

## Files

- `models.py` — `Book` and `Member` classes
- `database.py` — sets up the SQLite database and tables
- `library.py` — main logic (`Library` class) for all operations
- `main.py` — the menu-driven CLI you actually run

## How to run

```bash
python main.py
```

The first time you run it, it'll create a `library.db` file in the same folder — that's your database, no setup needed.

## Notes

- Fine is currently hardcoded at Rs.5/day and loan period at 14 days (see the constants at the top of `library.py` if you want to change them)
- This is CLI-only for now, might add a Tkinter GUI later
