from fastapi import APIRouter
from app.schemas.assistant import AssistantSettingsUpdate

router = APIRouter(
    prefix="/settings",
    tags=["Settings"]
)

@router.get("/")
def get_settings():
    return {
        "assistant_name": "Business Assistant",
        "tone": "friendly",
        "language": "English"
    }

@router.put("/")
def update_settings(settings: AssistantSettingsUpdate):
    return {
        "message": "Settings received successfully",
        "settings": settings
    }