from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from app.schemas.books import BookCreate, BookRead, BookUpdate
from app.database.client import db
from app.utils.deps import get_current_user

router = APIRouter()

@router.post("/", response_model=BookRead, status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate, current_user = Depends(get_current_user)):
    new_book = await db.book.create(
        data={
            **book.model_dump(),
            "userId": current_user.id
        }
    )
    return new_book

@router.get("/", response_model=List[BookRead])
async def get_books(current_user = Depends(get_current_user)):
    return await db.book.find_many(where={"userId": current_user.id})

@router.get("/{book_id}", response_model=BookRead)
async def get_book(book_id: str, current_user = Depends(get_current_user)):
    book = await db.book.find_first(where={"id": book_id, "userId": current_user.id})
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.patch("/{book_id}", response_model=BookRead)
async def update_book(book_id: str, book_update: BookUpdate, current_user = Depends(get_current_user)):
    existing_book = await db.book.find_first(where={"id": book_id, "userId": current_user.id})
    if not existing_book:
        raise HTTPException(status_code=404, detail="Book not found")

    updated_book = await db.book.update(
        where={"id": book_id},
        data=book_update.model_dump(exclude_unset=True)
    )
    return updated_book

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: str, current_user = Depends(get_current_user)):
    existing_book = await db.book.find_first(where={"id": book_id, "userId": current_user.id})
    if not existing_book:
        raise HTTPException(status_code=404, detail="Book not found")

    await db.book.delete(where={"id": book_id})
    return None
