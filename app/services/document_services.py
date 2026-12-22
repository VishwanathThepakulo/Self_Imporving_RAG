import asyncio
from langchain_docling.loader import DoclingLoader
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from langchain_docling.loader import DoclingLoader
from pathlib import Path
from fastapi import UploadFile
import tempfile
import os
from app.services.document_chunking import DocumentChunking


pipeline_options = PdfPipelineOptions()
pipeline_options.do_ocr = False

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
    }
)
class DocumentService:
    async def upload_pdf(self,file:UploadFile):
        try:
            with tempfile.NamedTemporaryFile(
                suffix=".pdf",
                delete=False
            ) as temp_file:

                content = await file.read()
                temp_file.write(content)
                temp_path = temp_file.name

            path = Path(temp_path)
            loader = DoclingLoader(file_path=str(path), converter=converter)
            document = loader.load()
            extract_text = '\n'.join(
                doc.page_content for doc in document
            )
            doc_chunk = DocumentChunking()
            chunked_docs = doc_chunk.doc_chunk(document)
            
            return {
                'content':extract_text,
                'file_size':len(content),
                'message':'PDF uploaded successfully', 
                'chunked_docs' : chunked_docs[0]
            }
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)
        

# up_pdf = input("enter pdf path : ").strip().strip('"').strip("'")
# doc_service = DocumentService()     
# result = asyncio.run(doc_service.upload_pdf(up_pdf))
# print(result)




















