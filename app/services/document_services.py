import asyncio
from langchain_docling.loader import DoclingLoader
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from langchain_docling.loader import DoclingLoader
from pathlib import Path

pipeline_options = PdfPipelineOptions()
pipeline_options.do_ocr = False

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
    }
)
class DocumentService:
    async def upload_pdf(self,file:str):
        path = Path(file)
        loader = DoclingLoader(file_path=str(path), converter=converter)
        document = loader.load()
        return {
            'content':document[0].page_content,
            'file_size':len(document),
            'message':'PDF uploaded successfully'
        }
        

up_pdf = input("enter pdf path : ").strip().strip('"').strip("'")
doc_service = DocumentService()     
result = asyncio.run(doc_service.upload_pdf(up_pdf))
print(result)




















