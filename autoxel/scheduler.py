from apscheduler.schedulers.background import BackgroundScheduler

from autoxel.config import SYNC_INTERVAL
from autoxel.sheets import sync_applications, dashboard, reports


scheduler = BackgroundScheduler()


def run_tasks():
    sync_applications()
    dashboard()
    reports()


def start_scheduler():
    scheduler.add_job(run_tasks, "interval", seconds=SYNC_INTERVAL)
    scheduler.start()
