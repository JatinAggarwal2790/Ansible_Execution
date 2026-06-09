from database.sqlite_manager import SessionLocal
from database.models import TaskEvent

def search(text):
    session=SessionLocal()

    rows=session.query(TaskEvent).filter(
        TaskEvent.stdout.contains(text)
    ).all()

    return rows
