import logging
from fastapi import APIRouter, status, HTTPException
from app.llm import generate_response
from app.schema import ChatRequest, ChatResponse
from app.storage import save_chat_record, get_chat_records

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health")
def health() -> dict[str, str]:
    logger.info("Health endpoint called")
    return {"status": "ok"}


@router.get("/greet")
def greet(name: str) -> dict[str, str]:
    clean_name = name.strip()
    if not clean_name:
        raise HTTPException(status_code=400, detail="Name cannot be empty or whitespace.")
    logger.info("Greet endpoint called for name=%s", clean_name)
    return {"message": f"Hello, {clean_name}!"}


@router.post("/chat", response_model=ChatResponse, status_code=status.HTTP_200_OK)
async def chat(req: ChatRequest) -> ChatResponse:
    logger.info("Chat endpoint called with query=%s, domain=%s", req.query, req.domain)

    try:
        
        result = await generate_response(req.query, req.max_tokens, req.domain)

       
        save_chat_record(result)

        
        return ChatResponse(**result)

    except HTTPException as e:
        raise e
    except Exception as e:
        logger.exception("Unexpected error in /chat endpoint")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/chat/history", response_model=list[dict])
def chat_history(limit: int = 50) -> list[dict]:
    logger.info("Chat history requested, limit=%s", limit)
    try:
        return get_chat_records(limit=limit)
    except Exception as e:
        logger.exception("Error retrieving chat history")
        raise HTTPException(status_code=500, detail="Could not retrieve chat history")
