from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class BookBase(BaseModel):
    title: str
    author: str
    totalPages: int
    coverUrl: Optional[str] = None
    status: Optional[str] = "PLAN_TO_READ"

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    totalPages: Optional[int] = None
    coverUrl: Optional[str] = None
    status: Optional[str] = None

class BookRead(BookBase):
    id: str
    userId: str
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True
