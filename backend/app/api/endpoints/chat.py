from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from app.services.vector_store import search_relevant_contexts
from app.services.llm import llm_service

router = APIRouter()

class ChatMessage(BaseModel):
    message: str
    history: List[Dict[str, str]] = [] # [{"role": "user", "content": "..."}]

@router.post("/message")
async def chat_message(
    chat_req: ChatMessage,
    x_user_id: Optional[str] = Header(None)
):
    if not x_user_id:
        raise HTTPException(status_code=401, detail="User ID required")
    
    # 1. Retrieve relevant contract chunks (RAG)
    # We retrieve top 3 chunks to fit in context
    context_chunks = search_relevant_contexts(user_id=x_user_id, query=chat_req.message, k=3)
    
    # 2. Call LLM to analyze
    llm_result = llm_service.analyze_claim(query=chat_req.message, context_chunks=context_chunks)
    
    return {
        "response": llm_result.get("final_recommendation", ""),
        "type": "claim_result" if llm_result.get("is_claim_consultation") else "text",
        "data": llm_result # Frontend will use this to render cards
    }
