from database.sqlite_manager import SessionLocal,purge
from parser.event_processor import build_task_event

class JobLoader:

    def __init__(self,client):
        self.client=client

    def load_job(self,job_id):
        purge()

        session=SessionLocal()
        count=0

        for event in self.client.get_job_events(job_id):
            session.add(build_task_event(job_id,event))
            count += 1

            if count % 500 == 0:
                session.commit()

        session.commit()
        session.close()
