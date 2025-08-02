from pydantic import BaseModel, Field

class BookBase(BaseModel):
    title: str = Field(..., min_length=1, example="Book Name Example")
    author: str = Field(..., min_length=1, example="Author Name Example")
    price: float = Field(..., gt=0, example=200)
    in_stock: bool = Field(..., example=True)

class BookCreate(BookBase):
    pass

class BookUpdate(BookBase):
    pass

class BookResponse(BookBase):
    id: int

    class Config:
        from_attributes = True
