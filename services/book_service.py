from uuid import uuid4
from schemas.book import BookCreate, Book
from repository import book_repository

def create_book(book_data: BookCreate) -> Book:
    book_dict = book_data.dict()
    book_dict["id"] = uuid4()
    book_repository.add_book(book_dict)
    return Book(**book_dict)

def list_books(status: str = None, author: str = None, sort_by: str = None):
    books = book_repository.get_all_books()
    if status:
        books = [b for b in books if b["status"] == status]
    if author:
        books = [b for b in books if b["author"].lower() == author.lower()]
    if sort_by == "title":
        books.sort(key=lambda x: x["title"])
    elif sort_by == "year":
        books.sort(key=lambda x: x["year"])
    return books

def get_book(book_id):
    return book_repository.get_book_by_id(book_id)

def remove_book(book_id):
    return book_repository.delete_book(book_id)