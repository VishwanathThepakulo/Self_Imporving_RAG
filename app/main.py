from fastapi import FastAPI, Depends
from app.database.mongodb import DataBaseConnection
from contextlib import asynccontextmanager


app = FastAPI(
    title='EvoRAG',
    description='Self-Imporving RAG System',
    version='1.0.0'
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    db = DataBaseConnection()
    try:
        await db.check_mongodb_connection()
        app.stste.db = db
        
        yield
        
    finally:
        await db.connection_closing()
    


@app.get("/")
async def root():
    return {
        'message':"Welcome to the EvoRAG",
        'status':'Running'
    }
    
    
@app.get('/health')
async def health():
    return {'status':'healthy'}































