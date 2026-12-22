from langchain_text_splitters import RecursiveCharacterTextSplitter

class DocumentChunking:
    
    
    
    def doc_chunk(self, doc_to_chunk):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )
        chunk = splitter.split_documents(doc_to_chunk)
        return chunk
        
        
        
chunk  = DocumentChunking()
chunk.doc_chunk        
        
        
        
        
        
        
        
        
        
        
        
        
        