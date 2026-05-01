from typing import Dict, List, Optional
from uuid import uuid4

from models.book import BOOKS


class BookRepository:
    def get_all(self) -> List[Dict]:
        return BOOKS

    def get_by_id(self, book_id: str) -> Optional[Dict]:
        return next((book for book in BOOKS if book["id"] == book_id), None)

    def create(self, book_data: Dict) -> Dict:
        book = {"id": str(uuid4()), **book_data}
        BOOKS.append(book)
        return book

    def delete(self, book_id: str) -> None:
        global BOOKS
        BOOKS[:] = [book for book in BOOKS if book["id"] != book_id]
