from fastapi import FastAPI
from app.api.v1.router import api_router
from app.core.config import settings
from contextlib import asynccontextmanager
from app.db.session import engine, Base
from  app.models import chat

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="Proyek Chatme Cevin", openapi_url=f"{settings.API_V1_STR}/openapi.json", lifespan = lifespan)

app.include_router(api_router, prefix=settings.API_V1_STR)
