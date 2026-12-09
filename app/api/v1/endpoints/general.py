from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.db.session import get_db
from app.core.config import settings
from app.schemas.schemas import ChatRequest, ChatResponse

router = APIRouter()

@router.get("/checkdb")
async def check_db(db:AsyncSession = Depends(get_db)):
    
    await db.execute(text("SELECT 1"))
    return {"status": "Database Connect"}


@router.get("/env")
def test_v1():
    
    return{"message": f"{settings.AI_APIKEY}"}


