from fastapi import FastAPI
from app.api import businesses, documents, chat, settings

# Create the application
app = FastAPI(
    title="Business AI API",
    description="Backend for our AI business assistant",
    version="1.0.0"
)
app.include_router(businesses.router)
app.include_router(businesses.router)
app.include_router(documents.router)
app.include_router(chat.router)
app.include_router(settings.router)

# First endpoint
@app.get("/")
def home():
    return {
        "message": "Business AI API is running!"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

# Business information endpoint
@app.get("/business")
def get_business():
    return {
        "name": "Example Business",
        "industry": "Restaurant",
        "description": "A local restaurant",
        "assistant_enabled": True
    }