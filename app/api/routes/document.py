from fastapi import APIRouter, UploadFile, File
from app.services.document_services import DocumentService

router = APIRouter()
document_service = DocumentService()


@router.post("/upload")
async def upload_document(file: UploadFile=File(...)):
    result = await document_service.upload_pdf(file)
    return result













 