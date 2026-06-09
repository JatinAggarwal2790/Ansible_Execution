from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column,Integer,String,Boolean,Text,DateTime,Index

class Base(DeclarativeBase):
    pass

class Job(Base):
    __tablename__="jobs"
    job_id=Column(Integer,primary_key=True)
    playbook=Column(String)
    status=Column(String)

class TaskEvent(Base):
    __tablename__="task_events"

    id=Column(Integer,primary_key=True,autoincrement=True)
    event_id=Column(Integer,index=True)
    job_id=Column(Integer,index=True)
    host=Column(String,index=True)
    play=Column(String,index=True)
    role=Column(String,index=True)
    task=Column(String,index=True)
    status=Column(String)
    changed=Column(Boolean)
    created=Column(DateTime, nullable=True)
    stdout=Column(Text)

Index("idx_host_play", TaskEvent.host, TaskEvent.play)
Index("idx_job_host", TaskEvent.job_id, TaskEvent.host)
