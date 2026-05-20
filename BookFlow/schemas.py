from pydantic import BaseModel, field_validator


class BookSchema(BaseModel):
    id: int
    title: str
    author: str
    isbn: str
    price: float

    @field_validator("price")
    def validate_price(cls, v):
        if v < 0:
            raise ValueError("Price cannot be negative")
        return v