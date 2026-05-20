from pydantic import BaseModel, field_validator
from datetime import date


class BookSchema(BaseModel):
    title: str
    author: str
    isbn: str
    price: float
    published_date: date

    @field_validator("isbn")
    def isbn_length(cls, v):
        if len(v) != 13:
            raise ValueError("ISBN must be 13 characters")
        return v

    @field_validator("price")
    def price_positive(cls, v):
        if v <= 0:
            raise ValueError("Price must be positive")
        return v

    @field_validator("published_date")
    def valid_date(cls, v):
        if v > date.today():
            raise ValueError("Future date not allowed")
        return v


class UserSchema(BaseModel):
    username: str
    password: str


# 🔐 Login Schema
class LoginSchema(BaseModel):
    username: str
    password: str