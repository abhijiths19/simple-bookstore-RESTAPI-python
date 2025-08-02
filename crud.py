from sqlalchemy.orm import Session
from models import Book
from schemas import BookCreate, BookUpdate

def get_all_books(db: Session):
    return db.query(Book).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def create_book(db: Session, book: BookCreate):
    new_book = Book(**book.dict())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def update_book(db: Session, book_id: int, book_data: BookUpdate):
    book = get_book_by_id(db, book_id)
    if book:
        for field, value in book_data.dict(exclude_unset=True).items():
            setattr(book, field, value)
        db.commit()
        db.refresh(book)
    return book

def delete_book(db: Session, book_id: int):
    book = get_book_by_id(db, book_id)
    if book:
        db.delete(book)
        db.commit()
    return book
