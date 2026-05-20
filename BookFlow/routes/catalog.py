from fastapi import APIRouter

router = APIRouter()

books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John",
        "isbn": "1234567890123",
        "price": 500
    },
    {
        "id": 2,
        "title": "AI Guide",
        "author": "Alice",
        "isbn": "9876543210123",
        "price": 700
    }
]


# GET /books
@router.get("/books")
def get_books():
    return books


# GET /books/{book_id}
@router.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    return {"message": "Book not found"}