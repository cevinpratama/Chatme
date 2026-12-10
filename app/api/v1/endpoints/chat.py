from fastapi import APIRouter, Depends
from app.core.config import settings
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.chat import ChatHistory
from app.schemas.schemas import  ChatRequest, ChatResponse, ChatHistoryOut

router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest, db: AsyncSession = Depends(get_db)):
    reply = f"{request.user_message} ko bilang?? yakin kau tanya itu?"

    new_chat = ChatHistory(
        user_message=request.user_message,
        ai_reply=reply,
    )
    db.add(new_chat)
    await db.commit()
    await db.refresh(new_chat)

    return {"ai_reply":new_chat.ai_reply}

@router.get("/", response_model = list[ChatHistoryOut])
async def get_chat(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ChatHistory).order_by(ChatHistory.id.desc()))
    chats = result.scalars().all()
    return chats
