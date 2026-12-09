from fastapi import FastAPI


app = FastAPI(
    title='EvoRAG',
    description='Self-Imporving RAG System',
    version='1.0.0'
)

@app.get("/")
async def root():
    return {
        'message':"Welcome to the EvoRAG",
        'status':'Running'
    }
    
    
@app.get('/health')
async def health():
    return {'status':'healthy'}































