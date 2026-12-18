from fastapi import FastAPI, Depends, Request, HTTPException
from app.database.mongodb import DataBaseConnection
from contextlib import asynccontextmanager
from app.schemas.document import DocumentCreation, DocumentUpdate
from app.api.routes.document import routs as documeny_router
from bson import ObjectId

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


app.include_router(
    document_router,
    prefix="/documents",
    tags=["Documents"]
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

@app.patch("/update_document/{doc_id}")
async def update_documents(
    doc_id: str,
    payload : DocumentUpdate,
    collection = Depends(get_collection)
    ):
    if not ObjectId.is_valid(doc_id):
            raise HTTPException(status_code=400, detail="Invalid document ID")
    update_fields = payload.model_dump(
        exclude={'source', 'chunk_index'},
        exclude_unset=True
    )
    if not update_fields:
        raise HTTPException(status_code=400, detail='no fields provided to update')
    
    result = await collection.update_one(
        {"_id": ObjectId(doc_id)},
        {'$set':update_fields}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail='document not found')
    
    return {
            "matched_count": result.matched_count,
            "modified_count": result.modified_count,  
        }


@app.delete("/delete_document/{doc_id}")
async def delete_documents(
    doc_id : str,
    collection = Depends(get_collection)
    ):
    if not ObjectId.is_valid(doc_id):
        raise HTTPException(status_code=400, detail='Invalid document ID')
    
    
    result = await collection.delete_one({"_id": ObjectId(doc_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Document not found")
    return {
        "deleted": True,
        "doc_id": doc_id,
        "deleted_count": result.deleted_count, 
    }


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
        # reload=True
    )
