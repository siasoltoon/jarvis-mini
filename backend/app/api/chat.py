from fastapi import APIRouter, HTTPException

from backend.app.core.config import get_settings
from backend.app.schemas.chat import ChatRequest, ChatResponse
from backend.app.services.ollama import (
    OllamaConnectionError,
    OllamaTimeoutError,
    OllamaUpstreamError,
    generate_chat_response,
)

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """Send one message to the configured local Ollama model."""
    settings = get_settings()

    try:
        answer, done = await generate_chat_response(request.message, settings)
    except OllamaTimeoutError:
        raise HTTPException(
            status_code=504,
            detail="Ollama did not respond in time. Try again or increase OLLAMA_TIMEOUT_SECONDS.",
        ) from None
    except OllamaConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama. Make sure Ollama is running and reachable.",
        ) from None
    except OllamaUpstreamError:
        raise HTTPException(
            status_code=502,
            detail="Ollama returned an invalid response or an upstream error.",
        ) from None

    return ChatResponse(
        response=answer,
        model=settings.ollama_model,
        done=done,
    )
