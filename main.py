from fastapi import FastAPI, Depends, Request
from app.database.mongodb import DataBaseConnection
from contextlib import asynccontextmanager
from app.schemas.document import DocumentCreation


@asynccontextmanager
async def lifespan(app: FastAPI):
    db = DataBaseConnection()
    try:
        await db.check_mongodb_connection()
        app.state.db = db
        yield 
    finally:
        await db.connection_closing()
    
app = FastAPI(
    title='EvoRAG',
    description='Self-Imporving RAG System',
    version='1.0.0',
    lifespan=lifespan
)

def get_collection(request: Request):
    return request.app.state.db.collection 
    
@app.post("/document")
async def insert_documents(
    document_content : DocumentCreation, 
    collection = Depends(get_collection)
    ):
    document_data = document_content.model_dump()
    result = await collection.insert_one(document_data)
    return {
        'message':'Document created successfully',
        'document_id':str(result.inserted_id)
    }

@app.get("/find_document")
async def get_documents(
    collection = Depends(get_collection)
    ):
    result = await collection.find().to_list(length=100)
    for doc in result:
        if "_id" in doc:
            doc["_id"] = str(doc["_id"])
    return result


@app.get("/")
async def root():
    return {
        'message':"Welcome to the EvoRAG",
        'status':'Running'
    }
    
    
@app.get('/health')
async def health():
    return {'status':'healthy'}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        'main:app',
        host='localhost',
        port=8500,
        reload=True
    )
