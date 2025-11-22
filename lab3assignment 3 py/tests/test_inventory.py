
import unittest
from library_manager.inventory import LibraryInventory
from library_manager.book import Book
import os

class InventoryTest(unittest.TestCase):
    def setUp(self):
        # use a temporary file in tests folder
        self.path = "tests_temp_catalog.json"
        if os.path.exists(self.path):
            os.remove(self.path)
        self.inv = LibraryInventory(self.path)

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_add_and_search(self):
        b = Book("Test Book","Author","TISBN")
        self.inv.add_book(b)
        found = self.inv.search_by_isbn("TISBN")
        self.assertIsNotNone(found)
        self.assertEqual(found.title, "Test Book")

    def test_issue_return(self):
        b = Book("Another","Auth","T2")
        self.inv.add_book(b)
        ok = self.inv.issue_book("T2")
        self.assertTrue(ok)
        ok2 = self.inv.return_book("T2")
        self.assertTrue(ok2)

if __name__ == '__main__':
    unittest.main()
