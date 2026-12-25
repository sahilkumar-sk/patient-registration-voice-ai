import os
import secrets
from typing import Optional

from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader


api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def require_api_key(
    api_key: Optional[str] = Security(api_key_header),
):
    """Protect patient data when API_KEY is set. Without it, the API is open."""
    expected = os.environ.get("API_KEY", "").strip()

    if not expected:
        return

    if not api_key or not secrets.compare_digest(
        api_key.encode(),
        expected.encode(),
    ):
        raise HTTPException(
            status_code=401,
            detail="Missing or invalid API key",
        )
