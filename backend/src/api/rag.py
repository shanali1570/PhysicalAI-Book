from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from backend.src.services.rag_service import RAGService # Assuming RAGService is in backend.src.services

router = APIRouter(
    prefix="/rag",
    tags=["RAG Chatbot"],
)

class RAGQuery(BaseModel):
    query: str
    context: Optional[str] = None

@router.post("/query")
async def rag_query(rag_query: RAGQuery, rag_service: RAGService = Depends(RAGService)):
    if not rag_query.query:
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    try:
        response = rag_service.query_rag(query=rag_query.query, context=rag_query.context)
        return {"answer": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"RAG query failed: {str(e)}",)
