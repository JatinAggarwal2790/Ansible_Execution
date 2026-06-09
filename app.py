from fastapi import FastAPI
from api.routes import router
from database.sqlite_manager import init_db

app=FastAPI(title='Ansible Execution Viewer')

init_db()
app.include_router(router)

@app.get('/health')
def health():
    return {'status':'ok'}
