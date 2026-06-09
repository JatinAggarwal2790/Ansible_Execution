from database.models import TaskEvent

STATUS_MAP={
    'runner_on_ok':'ok',
    'runner_on_failed':'failed',
    'runner_on_skipped':'skipped',
    'runner_on_unreachable':'unreachable'
}

def build_task_event(job_id,event):
    return TaskEvent(
        event_id=event.get('id'),
        job_id=job_id,
        host=event.get('host_name'),
        play=event.get('play'),
        role=event.get('role'),
        task=event.get('task'),
        status=STATUS_MAP.get(event.get('event'),
                              event.get('event')),
        changed=event.get('changed',False),
        stdout=event.get('stdout','')
    )
