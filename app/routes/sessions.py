from fastapi import APIRouter, HTTPException, Depends
from datetime import datetime
from app.schemas.sessions import SessionCreate, SessionRead, SessionEnd
from app.database.client import db
from app.utils.deps import get_current_user

router = APIRouter()

@router.post("/start", response_model=SessionRead)
async def start_session(session_in: SessionCreate, current_user = Depends(get_current_user)):
    # Verify book belongs to user
    book = await db.book.find_first(where={"id": session_in.bookId, "userId": current_user.id})
    if not book:
         raise HTTPException(status_code=404, detail="Book not found")

    new_session = await db.readingsession.create(
        data={
            "bookId": session_in.bookId,
            "startTime": session_in.startTime or datetime.utcnow()
        }
    )

    # Update book status to READING if it was PLAN_TO_READ
    if book.status == "PLAN_TO_READ":
        await db.book.update(
            where={"id": book.id},
            data={"status": "READING"}
        )

    return new_session

@router.post("/{session_id}/end", response_model=SessionRead)
async def end_session(session_id: str, session_end: SessionEnd, current_user = Depends(get_current_user)):
    # Verify session exists and belongs to a book owned by user
    # Detailed query to ensure ownership
    session = await db.readingsession.find_unique(
        where={"id": session_id},
        include={"book": True}
    )

    if not session or session.book.userId != current_user.id:
        raise HTTPException(status_code=404, detail="Session not found")

    if session.endTime:
         raise HTTPException(status_code=400, detail="Session already ended")

    end_time = datetime.utcnow()
    # Calculate duration
    start_time = session.startTime
    # Ensure timezone aware/naive consistency if needed, assuming naive utc here for simplicity as per setup
    duration = int((end_time - start_time).total_seconds())

    updated_session = await db.readingsession.update(
        where={"id": session_id},
        data={
            "endTime": end_time,
            "pagesRead": session_end.pagesRead,
            "durationSeconds": duration
        }
    )

    return updated_session

@router.get("/", response_model=list[SessionRead])
async def get_sessions(current_user = Depends(get_current_user)):
    sessions = await db.readingsession.find_many(
        where={"book": {"userId": current_user.id}},
        order={"startTime": "desc"}
    )
    return sessions
