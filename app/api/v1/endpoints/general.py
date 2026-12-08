from fastapi import APIRouter, Depends
from app.core.config import settings
from app.schemas.schemas import ChatRequest, ChatResponse

router = APIRouter()

@router.get("/")
def test_v1():
    
    return{"message": f"{settings.AI_APIKEY}"}


@router.post("/", response_model =ChatResponse)
def chat(request: ChatRequest):
    return {"ai_reply":f"yakin abang nanya ini? {request.user_message}"}
