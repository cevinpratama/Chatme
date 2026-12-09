from fastapi import APIRouter
from app.api.v1.endpoints import general, chat

api_router = APIRouter()

api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(general.router, tags=["general"])
