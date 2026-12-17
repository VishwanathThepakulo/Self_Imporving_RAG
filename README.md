EvoRAG implementation tracker
1. Current
   Project setup
   Environment, dependencies, folder structure and FastAPI.

2. MongoDB integration
   Connection management, collections and repositories.

3. Document ingestion
   PDF extraction, chunking and metadata.

4. Embedding engine
   Batch embeddings and vector storage.

5. Advanced retrieval
   Vector search, BM25, hybrid search and reranking.

6. LangGraph workflow
   State, nodes, edges and orchestration.

7. Evaluation and self-improvement
   RAGAS, failure detection and experiments.

8. Production deployment
   Testing, Docker, monitoring and deployment.


Phase 1: Database Integration
Current phase

1. MongoDB connection using AsyncMongoClient Done
2. FastAPI Lifespan Done
3. Dependency Injection Done
4. Implement CRUD operations Next

Phase 2: RAG Ingestion
- PDF upload API
- PDF text extraction
- Document chunking
- Generate embeddings
- Store chunks and embeddings in MongoDB
  
  Phase 3: RAG Retrieval
- Query embedding
- Vector search
- Hybrid search
- Reranking
  
  Phase 4: RAG Generation
- Context construction
- LLM integration
- Answer generation
  
  Phase 5: Self-Improvement
- Evaluation agent
- Retrieval quality evaluation
- Query rewriting
- Adaptive chunking
- Feedback and learning