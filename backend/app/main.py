from fastapi import FastAPI, requests, status, HTTPException, Depends
from backend.database.init_db import init_db
from contextlib import asynccontextmanager
from backend.database.database import get_session
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from backend.scheduler.scheduler import scheduler
from backend.app.routes.user import user


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    scheduler.start()
    yield
    scheduler.shutdown()



app = FastAPI(lifespan=lifespan)
app.include_router(user)


@app.get("/health_check", status_code=status.HTTP_200_OK)
async def health_check(session: AsyncSession = Depends(get_session)):
    try:
        await session.execute(text("Select 1"))

        return {"Status": "Healthy", "Database Status": "Connected"}
    except:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE)

