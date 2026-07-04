from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.database import AsyncSessionLocal

async def expire_reservation():
    async with AsyncSessionLocal() as session:

        print("reservation check")

        await session.commit()
