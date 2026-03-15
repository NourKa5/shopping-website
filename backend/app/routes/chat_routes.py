from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.chat import ChatRequest, ChatResponse
from app.controllers import chat_controller

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=ChatResponse)
def chat(data: ChatRequest, db: Session = Depends(get_db)):
    return chat_controller.chat(data.message, data.session_id, db)

@router.get("/prompts-remaining/{session_id}")
def prompts_remaining(session_id: str):
    used = chat_controller.get_prompt_count(session_id)
    return {"prompts_used": used, "prompts_remaining": max(0, 5 - used)}
