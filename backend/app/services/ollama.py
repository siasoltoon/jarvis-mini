import httpx

from backend.app.core.config import Settings


class OllamaConnectionError(Exception):
    """Ollama could not be reached."""


class OllamaTimeoutError(Exception):
    """Ollama did not respond before the configured timeout."""


class OllamaUpstreamError(Exception):
    """Ollama returned an unsuccessful or invalid response."""


async def generate_chat_response(message: str, settings: Settings) -> tuple[str, bool]:
    url = f"{settings.ollama_base_url.rstrip('/')}/api/chat"
    payload = {
        "model": settings.ollama_model,
        "messages": [{"role": "user", "content": message}],
        "stream": False,
    }

    timeout = httpx.Timeout(settings.ollama_timeout_seconds)
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
    except httpx.TimeoutException as exc:
        raise OllamaTimeoutError from exc
    except httpx.ConnectError as exc:
        raise OllamaConnectionError from exc
    except httpx.HTTPStatusError as exc:
        raise OllamaUpstreamError from exc
    except httpx.RequestError as exc:
        raise OllamaConnectionError from exc

    try:
        data = response.json()
        answer = data["message"]["content"]
        done = data.get("done", True)
        if not isinstance(answer, str) or not answer.strip():
            raise ValueError("Empty response")
        if not isinstance(done, bool):
            done = True
    except (ValueError, KeyError, TypeError) as exc:
        raise OllamaUpstreamError from exc

    return answer.strip(), done
