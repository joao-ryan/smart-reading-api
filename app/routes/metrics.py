from fastapi import APIRouter, Depends
from app.schemas.metrics import MetricsRead
from app.database.client import db
from app.utils.deps import get_current_user

router = APIRouter()

@router.get("/", response_model=MetricsRead)
async def get_metrics(current_user = Depends(get_current_user)):
    # Total books completed
    total_books = await db.book.count(where={"userId": current_user.id, "status": "COMPLETED"})

    # Total pages read (sum from all sessions)
    # Prisma aggregation is a bit tricky in async python client sometimes, ensuring we handle None
    sessions = await db.readingsession.find_many(
        where={"book": {"userId": current_user.id}}
    )
    total_pages = sum(session.pagesRead for session in sessions)

    # Simple streak calculation (consecutive days with sessions)
    # This is a simplified version
    streak = 0

    if sessions:
        dates = sorted(set(s.startTime.date() for s in sessions), reverse=True)
        from datetime import date, timedelta
        today = date.today()

        if dates and (dates[0] == today or dates[0] == today - timedelta(days=1)):
             for i in range(len(dates)):
                if i == 0:
                    streak = 1
                    continue

                if dates[i-1] - dates[i] == timedelta(days=1):
                    streak += 1
                else:
                    break

    # Average reading time (total duration / total sessions)
    total_duration = sum(session.durationSeconds for session in sessions)
    avg_time = total_duration / len(sessions) if sessions else 0.0

    return MetricsRead(
        totalBooksRead=total_books,
        totalPagesRead=total_pages,
        readingStreak=streak,
        averageReadingTime=avg_time
    )
