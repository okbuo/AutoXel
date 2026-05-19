from fastapi import FastAPI
import uvicorn

from autoxel.scheduler import start_scheduler, run_tasks
from autoxel.sheets import initialize

app = FastAPI(title="Autoxel")


@app.get("/")
def home():
    return {
        "name": "Autoxel",
        "status": "running",
    }


@app.post("/sync")
def sync():
    run_tasks()

    return {
        "success": True,
        "message": "Synchronization completed",
    }


def start():
    initialize()
    start_scheduler()

    uvicorn.run(
        "autoxel.main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
    )
