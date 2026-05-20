from fastapi import FastAPI, Depends, BackgroundTasks, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_

from database import get_db, engine, Base
from models import Book, User
from schemas import BookSchema, UserSchema, LoginSchema
from auth import hash_password, verify_password, create_token, get_current_user

app = FastAPI()


# 🔹 Create Tables
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


# 🔹 Background Logger
def log_event(message: str):
    with open("log.txt", "a") as f:
        f.write(message + "\n")


# 🔐 Register
@app.post("/register")
async def register(user: UserSchema, db: AsyncSession = Depends(get_db)):
    try:
        stmt = select(User).where(User.username == user.username)
        result = await db.execute(stmt)

        if result.scalar_one_or_none():
            raise HTTPException(status_code=400, detail="User already exists")

        password = str(user.password)

        if len(password) > 72:
            password = password[:72]

        hashed_pw = hash_password(password)

        new_user = User(
            username=user.username,
            password=hashed_pw
        )

        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)

        return {"message": "User registered successfully"}

    except Exception as e:
        print("ERROR:", e)   # 🔴 important
        raise HTTPException(status_code=500, detail=str(e))


# 🔐 Login
@app.post("/login")
async def login(user: LoginSchema, db: AsyncSession = Depends(get_db)):
    stmt = select(User).where(User.username == user.username)
    result = await db.execute(stmt)
    db_user = result.scalar_one_or_none()

    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({"sub": user.username})

    return {"access_token": token}


# ✅ Add Book (Protected)
@app.post("/books")
async def create_book(
    book: BookSchema,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    user: str = Depends(get_current_user)
):
    new_book = Book(**book.model_dump())  # ✅ FIXED

    db.add(new_book)
    await db.commit()
    await db.refresh(new_book)

    background_tasks.add_task(log_event, "New Book Added")

    return {"msg": f"Book added by {user}"}


# 🔍 Search Books
@app.get("/books/search")
async def search_books(query: str, db: AsyncSession = Depends(get_db)):
    stmt = select(Book).where(
        or_(
            Book.title.ilike(f"%{query}%"),
            Book.author.ilike(f"%{query}%")
        )
    )

    result = await db.execute(stmt)
    return result.scalars().all()