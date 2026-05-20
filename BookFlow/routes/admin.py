from fastapi import APIRouter
from schemas import BookSchema

router = APIRouter()

books = []


# POST /admin/books
@router.post("/admin/books")
def add_book(book: BookSchema):
    books.append(book.dict())

    return {
        "message": "Book added",
        "book": book
    }


# PUT /admin/books/{book_id}
@router.put("/admin/books/{book_id}")
def update_book(book_id: int, updated_book: BookSchema):

    for i, book in enumerate(books):
        if book["id"] == book_id:
            books[i] = updated_book.dict()

            return {
                "message": "Book updated",
                "book": updated_book
            }

    return {"message": "Book not found"}


# DELETE /admin/books/{book_id}
@router.delete("/admin/books/{book_id}")
def delete_book(book_id: int):

    for i, book in enumerate(books):
        if book["id"] == book_id:
            deleted = books.pop(i)

            return {
                "message": "Book deleted",
                "book": deleted
            }

    return {"message": "Book not found"}