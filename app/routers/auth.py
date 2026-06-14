from fastapi import APIRouter, Depends
from app.core.github_client import github_get, get_token
from app.models.schemas import AuthenticatedUser

router = APIRouter()


@router.get(
    "/me",
    response_model=AuthenticatedUser,
    summary="Get authenticated user",
    description="Verify your GitHub PAT and retrieve the associated user profile.",
)
async def get_authenticated_user(token: str = Depends(get_token)):
    data = await github_get("/user", token)
    return AuthenticatedUser(
        login=data["login"],
        name=data.get("name"),
        email=data.get("email"),
        avatar_url=data["avatar_url"],
        html_url=data["html_url"],
        public_repos=data["public_repos"],
        followers=data["followers"],
        following=data["following"],
    )
