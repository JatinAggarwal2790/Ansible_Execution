from fastapi import APIRouter
from database.sqlite_manager import SessionLocal
from database.models import TaskEvent

router=APIRouter()

@router.get("/host/{hostname}")
def host_view(hostname:str):

    session=SessionLocal()

    rows=session.query(TaskEvent).filter(
        TaskEvent.host==hostname
    ).all()

    return [
        {
            "play":r.play,
            "task":r.task,
            "status":r.status
        }
        for r in rows
    ]
