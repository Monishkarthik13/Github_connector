import httpx
from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.config import settings

security = HTTPBearer(auto_error=False)

GITHUB_API_BASE = settings.github_api_base_url


def _build_headers(token: str) -> dict:
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def get_token(
    credentials: HTTPAuthorizationCredentials = Security(security),
) -> str:
    """
    Resolve PAT from:
      1. Authorization: Bearer <token> header (per-request)
      2. GITHUB_PAT environment variable (fallback)
    """
    if credentials and credentials.credentials:
        return credentials.credentials
    if settings.github_pat:
        return settings.github_pat
    raise HTTPException(
        status_code=401,
        detail=(
            "No GitHub token provided. Pass it via the Authorization header "
            "(Bearer <PAT>) or set GITHUB_PAT in your .env file."
        ),
    )


async def github_get(path: str, token: str, params: dict | None = None) -> dict | list:
    url = f"{GITHUB_API_BASE}{path}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=_build_headers(token), params=params)
    return _handle_response(response)


async def github_post(path: str, token: str, payload: dict) -> dict:
    url = f"{GITHUB_API_BASE}{path}"
    async with httpx.AsyncClient() as client:
        response = await client.post(url, headers=_build_headers(token), json=payload)
    return _handle_response(response)


def _handle_response(response: httpx.Response) -> dict | list:
    if response.status_code == 401:
        raise HTTPException(status_code=401, detail="Invalid or expired GitHub token.")
    if response.status_code == 403:
        raise HTTPException(status_code=403, detail="GitHub API rate limit exceeded or insufficient permissions.")
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail="Resource not found on GitHub.")
    if response.status_code == 422:
        raise HTTPException(status_code=422, detail=f"Validation error from GitHub: {response.json()}")
    if not response.is_success:
        raise HTTPException(
            status_code=response.status_code,
            detail=f"GitHub API error: {response.text}",
        )
    return response.json()
