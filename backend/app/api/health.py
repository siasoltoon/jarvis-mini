from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
async def health() -> dict[str, str]:
    """Basic process health check; does not depend on external services."""
    return {"status": "ok", "service": "jarvis-mini"}


@router.get("/ready")
async def ready() -> dict[str, str]:
    """Initial readiness check. Dependency checks will be added in a later phase."""
    return {"status": "ready", "service": "jarvis-mini"}
