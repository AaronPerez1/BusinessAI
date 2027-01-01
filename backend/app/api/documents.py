from fastapi import APIRouter, UploadFile, File

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.get("/")
def get_documents():
    return {
        "message": "Document management endpoint",
        "documents": []
    }


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    return {
        "message": "Document received successfully",
        "filename": file.filename,
        "content_type": file.content_type
    }