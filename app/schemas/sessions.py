from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SessionBase(BaseModel):
    bookId: str
    startTime: Optional[datetime] = None

class SessionCreate(SessionBase):
    pass

class SessionEnd(BaseModel):
    pagesRead: int

class SessionRead(SessionBase):
    id: str
    endTime: Optional[datetime]
    pagesRead: int
    durationSeconds: int

    class Config:
        from_attributes = True
