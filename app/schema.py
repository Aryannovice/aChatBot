from datetime import datetime
from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    query: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="User query for the chatbot",
        examples=["Tell me a current affair"],
    )
    max_tokens: int = Field(
        200,
        ge=1,
        le=500,
        description="Maximum tokens to generate",
        examples=[200],
    )
    domain: Literal["general", "finance"] = Field(
        "general",
        description="Response behavior domain",
        examples=["general"],
        
    )

    @field_validator("query")
    @classmethod
    def validate_query(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Query cannot be empty or whitespace.")
        return value


class ChatResponse(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    reply: str = Field(..., min_length=1, description="Model reply")
    model: str = Field(..., description="Model used for generation")
    tokens_used: int = Field(..., ge=0, description="Total tokens consumed")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    domain: str = Field(..., description="Domain of the chatbot",min_length = 1)

    # @field_validator("reply")
    # @classmethod
    # def validate_reply(cls, value: str) -> str:
    #     value = value.strip()
    #     if not value:
    #         raise ValueError("Reply cannot be empty.")
    #     return value