
"""LibraryInventory manages a catalog of Book objects with JSON persistence."""
import json
from pathlib import Path
from typing import List, Optional
from .book import Book
import logging

logger = logging.getLogger(__name__)

class LibraryInventory:
    def __init__(self, storage_path: str):
        self.storage = Path(storage_path)
        self.books: List[Book] = []
        self._load()

    def _load(self):
        try:
            if self.storage.exists():
                with self.storage.open('r', encoding='utf-8') as f:
                    data = json.load(f)
                for item in data:
                    b = Book(item.get("title",""), item.get("author",""), item.get("isbn",""), item.get("status","available"))
                    self.books.append(b)
                logger.info("Loaded %d books from %s", len(self.books), self.storage)
            else:
                logger.info("Storage file does not exist, starting with empty catalog: %s", self.storage)
        except Exception as e:
            logger.error("Failed to load storage: %s", e)
            # start empty on error to be robust
            self.books = []

    def _save(self):
        try:
            data = [b.to_dict() for b in self.books]
            with self.storage.open('w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)
            logger.info("Saved %d books to %s", len(self.books), self.storage)
        except Exception as e:
            logger.error("Failed to save storage: %s", e)

    def add_book(self, book: Book) -> None:
        # prevent duplicate ISBNs
        if any(b.isbn == book.isbn for b in self.books):
            raise ValueError("A book with this ISBN already exists.")
        self.books.append(book)
        self._save()

    def search_by_title(self, title_substr: str):
        q = title_substr.strip().lower()
        return [b for b in self.books if q in b.title.lower()]

    def search_by_isbn(self, isbn: str) -> Optional[Book]:
        for b in self.books:
            if b.isbn == isbn.strip():
                return b
        return None

    def display_all(self):
        return list(self.books)

    def issue_book(self, isbn: str) -> bool:
        b = self.search_by_isbn(isbn)
        if b is None:
            return False
        result = b.issue()
        if result:
            self._save()
        return result

    def return_book(self, isbn: str) -> bool:
        b = self.search_by_isbn(isbn)
        if b is None:
            return False
        result = b.return_book()
        if result:
            self._save()
        return result
