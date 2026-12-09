from fastapi import APIRouter
from app.api.v1.endpoints import general

api_router = APIRouter()

api_router.include_router(general.router, prefix="/testv1", tags=["test"])
api_router.include_router(general.router, prefix="/chat", tags=["chat"])
api_router.include_router(general.router, prefix="/check_db", tags=["check_db"])