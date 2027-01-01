from fastapi import APIRouter
from app.schemas.chat import ChatRequest

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.get("/")
def chat_status():
    return {
        "message": "Chat endpoint is ready"
    }


@router.post("/")
def send_message(chat: ChatRequest):
    return {
        "business_id": chat.business_id,
        "customer_message": chat.message,
        "reply": "Your message was received!"
    }