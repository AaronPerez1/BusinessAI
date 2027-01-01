from fastapi import APIRouter
from app.schemas.business import BusinessCreate

router = APIRouter(
    prefix="/businesses",
    tags=["Businesses"]
)

@router.get("/")
def get_businesses():
    return {
        "message": "Business management endpoint",
        "businesses": []
    }

@router.post("/")
def create_business(business: BusinessCreate):
    return {
        "message": "Business received successfully",
        "business": business
    }