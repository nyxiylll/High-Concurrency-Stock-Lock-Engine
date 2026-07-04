from apscheduler.schedulers.asyncio import AsyncIOScheduler

from backend.scheduler.jobs import expire_reservation

scheduler = AsyncIOScheduler()


scheduler.add_job(
    expire_reservation,
    trigger="interval",
    minutes=1,
)
