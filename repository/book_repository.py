from typing import List, Optional
from uuid import UUID
from models.data import books_data

def get_all_books() -> List[dict]:
    return books_data

def get_book_by_id(book_id: UUID) -> Optional[dict]:
    return next((book for book in books_data if book["id"] == book_id), None)

def add_book(book: dict) -> dict:
    books_data.append(book)
    return book

def delete_book(book_id: UUID) -> bool:
    book = get_book_by_id(book_id)
    if book:
        books_data.remove(book)
        return True
    return False