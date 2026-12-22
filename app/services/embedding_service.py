from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingService:
    def __init__(self):
        self.embedding_model = HuggingFaceEmbeddings(
            model_name = 'sentence-transformers/all-MiniLM-L6-v2'
        )
        
    def generate_embeddings(self, documents):
        texts = [doc.page_content for doc in documents]
        embeddings = self.embedding_model.embed_documents(texts)
        return embeddings
        
        
        
        
        
        
        
        
        
        