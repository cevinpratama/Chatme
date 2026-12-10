from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ChatRequest(BaseModel):
    user_message: str

class ChatResponse(BaseModel):
    ai_reply: str

class ChatHistoryOut(BaseModel):
    id:int
    user_message:str
    ai_reply:str
    create_at:datetime

    model_config = ConfigDict(from_attributes=True)