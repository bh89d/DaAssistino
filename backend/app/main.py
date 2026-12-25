from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.redis import redis_client

app = FastAPI(title= "DaAssisino API")
DbSession = Annotated[AsyncSession, Depends(get_db)]

@app.get("/health")
async def health(db: DbSession):
    try:
        await db.execute(text("SELECT 1"))
    except Exception as e:
        raise HTTPException(status_code=503, detail="Database unavailable") from e

    try:
        await redis_client.ping()
    except Exception as e:
        raise HTTPException(status_code=503, detail="Cache unavailable") from e

    return {'status':'ok','database':'up','cache':'up'}