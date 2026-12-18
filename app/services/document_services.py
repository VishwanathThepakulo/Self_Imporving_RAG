import asyncio
from langchain_docling.loader import DoclingLoader

class DocumentService:
    async def upload_pdf(self,file:str):
        loader = DoclingLoader(file_path = str(file))
        document = loader.load()
        return {
            'file_size':len(document),
            'message':'PDF uploaded successfully'
        }
        

up_pdf = input("enter pdf path : ").strip().strip('"').strip("'")
doc_service = DocumentService()     
result = asyncio.run(doc_service.upload_pdf(up_pdf))
print(result)




















