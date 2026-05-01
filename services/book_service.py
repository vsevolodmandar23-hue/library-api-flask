from typing import Dict, List, Optional

from repository.book_repository import BookRepository


class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    def get_books(self, status: Optional[str] = None, author: Optional[str] = None, sort_by: Optional[str] = None) -> List[Dict]:
        books = list(self.repository.get_all())

        if status:
            books = [book for book in books if book["status"] == status]
        if author:
            books = [book for book in books if book["author"].lower() == author.lower()]

        if sort_by == "title":
            books.sort(key=lambda book: book["title"].lower())
        elif sort_by == "year":
            books.sort(key=lambda book: book["year"])

        return books

    def get_book(self, book_id: str) -> Optional[Dict]:
        return self.repository.get_by_id(book_id)

    def create_book(self, book_data: Dict) -> Dict:
        return self.repository.create(book_data)

    def delete_book(self, book_id: str) -> None:
        self.repository.delete(book_id)
