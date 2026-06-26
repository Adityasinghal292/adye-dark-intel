"""Celery app factory."""
from celery import Celery
from celery.schedules import crontab

from app.core.config import settings

celery_app = Celery("adye", broker=settings.CELERY_BROKER_URL,
                    backend=settings.CELERY_RESULT_BACKEND)
celery_app.conf.timezone = "UTC"
celery_app.conf.beat_schedule = {
    "sync-cisa-kev-hourly": {
        "task": "app.workers.tasks.sync_cisa_kev_task",
        "schedule": crontab(minute=0),
    },
    "sync-urlhaus-15m": {
        "task": "app.workers.tasks.sync_urlhaus_task",
        "schedule": crontab(minute="*/15"),
    },
}
celery_app.autodiscover_tasks(["app.workers"])
