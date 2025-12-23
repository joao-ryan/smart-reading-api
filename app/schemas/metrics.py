from pydantic import BaseModel

class MetricsRead(BaseModel):
    totalBooksRead: int
    totalPagesRead: int
    readingStreak: int
    averageReadingTime: float
