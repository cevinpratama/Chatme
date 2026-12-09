from fastapi import APIRouter
from app.db.session import get_db
from app.core.config import settings
from app.schemas.schemas import ChatRequest, ChatResponse

router = APIRouter()

@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    return{"ai_reply":f"{request.user_message} ko bilang?? yakin kau tanya itu?"}
