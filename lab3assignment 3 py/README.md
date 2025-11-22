
# Library Inventory Manager

Author: Vibhash Kumar Giri
Roll No: 2501010069
Course: B. Tech CSE Core Section B

This project implements a lightweight command-line Library Inventory Manager using Object-Oriented design.
Features:
- Book class with title, author, isbn and status.
- LibraryInventory class with JSON persistence (data/catalog.json).
- CLI at /cli/main.py with menu-driven interface: add, issue, return, view, search.
- Robust file handling and basic logging.
- Packaged as a Python package (library_manager).

Usage:
1. From project root, run: `python3 cli/main.py`
2. The program will read and write `data/catalog.json` for persistence.
3. Follow prompts in the menu.

Files:
- library_manager/book.py
- library_manager/inventory.py
- cli/main.py
- data/catalog.json (sample)
- tests/test_inventory.py (basic tests)
- README.md

This project is implemented to match the assignment "Library Inventory Manager" (see uploaded PDF for requirements).
