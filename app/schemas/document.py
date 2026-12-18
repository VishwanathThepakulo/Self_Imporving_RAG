from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

class DocumentCreation(BaseModel):
    content : str
    source : str
    metadata : Optional[Dict[str, Any]] = None
    chunk_index : int = 0
    
    
class DocumentUpdate(BaseModel):
    content: Optional[str] = None
    source: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None
    chunk_index: Optional[int] = None
    
    

    
    
    

    
    
    
    
    
# from pydantic import BaseModel, Field

# class DocumentCreate(BaseModel):

#     content: str = Field(
#         ...,
#         min_length=1,
#         description="Document content"
#     )

#     source: str = Field(
#         default="manual",
#         description="Document source"
#     )