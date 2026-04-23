import logging
from fastapi import HTTPException
from openai import AsyncOpenAI
from app.config import OPENAI_API_KEY
from datetime import datetime

logger = logging.getLogger(__name__)

client: AsyncOpenAI | None = AsyncOpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None


async def generate_response(query: str, max_tokens: int, domain: str = "general") -> dict:
    if client is None:
        logger.error("OPENAI_API_KEY not set")
        raise HTTPException(status_code=500, detail="OpenAI API key is not configured")

    try:
        # Choose system prompt based on domain
        system_prompt = "You are a helpful assistant."  # default
        if domain == "finance":
            system_prompt = (
                "You are a chatbot specialized in finance. "
                "Answer concisely with financial insights, market context, and clear reasoning."
            )

        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query},
            ],
            max_tokens=max_tokens,
        )
        choice = response.choices[0]
        reply_text = (choice.message.content or "").strip()
        if not reply_text:
            logger.error("Empty response content from model")
            raise HTTPException(status_code=502, detail="Model returned an empty response")

            

        
        return {
            "reply": reply_text,
            "model": response.model,
            "tokens_used": response.usage.total_tokens,
            "created_at": datetime.utcfromtimestamp(response.created),
            "id": response.id,
            "domain": domain,
        }

    except Exception as e:
        logger.exception("Error during OpenAI API call")
        raise HTTPException(status_code=502, detail=f"LLM request failed: {str(e)}")
