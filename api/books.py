from fastapi import APIRouter, HTTPException, status
from schemas.book import Book, BookCreate
from services import book_service
from uuid import UUID

router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/", response_model=list[Book])
async def get_books(status: str = None, author: str = None, sort_by: str = None):
    return book_service.list_books(status, author, sort_by)

@router.get("/{book_id}", response_model=Book)
async def get_book(book_id: UUID):
    book = book_service.get_book(book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book

@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
async def add_book(book: BookCreate):
    return book_service.create_book(book)

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: UUID):
    deleted = book_service.remove_book(book_id)
    if not deleted:
        # Ідемпотентність: якщо книги немає, все одно повертаємо 204
        return