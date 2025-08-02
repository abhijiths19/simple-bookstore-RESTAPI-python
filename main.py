from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import Base, engine, get_db
from schemas import BookCreate, BookResponse, BookUpdate
import crud 

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bookstore API",
    description="Simple REST API to manage books in a bookstore",
    version="1.0.0"
)

@app.get("/", summary="Home")
def read_root():
    return {"message": "Welcome to the Bookstore API!"}

@app.get("/books", response_model=List[BookResponse], summary="View All Books")
def get_books(db: Session = Depends(get_db)):
    return crud.get_all_books(db)

@app.post("/books", response_model=BookResponse, status_code=201, summary="Add a New Book")
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    if not book.title or not book.author:
        raise HTTPException(status_code=400, detail="Title and Author are required.")
    if book.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be positive.")
    return crud.create_book(db, book)

@app.get("/books/{book_id}", response_model=BookResponse, summary="View Book Details")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.put("/books/{book_id}", response_model=BookResponse, summary="Update Book")
def update_book(book_id: int, book: BookUpdate, db: Session = Depends(get_db)):
    updated = crud.update_book(db, book_id, book)
    if not updated:
        raise HTTPException(status_code=404, detail="Book not found")
    return updated

@app.delete("/books/{book_id}", summary="Delete Book")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_book(db, book_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": f"Book with ID {book_id} deleted successfully"}
