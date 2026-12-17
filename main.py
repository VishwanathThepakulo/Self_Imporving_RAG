from fastapi import FastAPI, Depends, Request
from app.database.mongodb import DataBaseConnection
from contextlib import asynccontextmanager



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
    
@app.get("/document")
async def get_users(collection = Depends(get_collection)):
    docs = await collection.find().to_list(length=100)
    return docs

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
        port=8500
    )
