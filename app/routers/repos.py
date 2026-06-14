from fastapi import APIRouter, Depends, Query
from app.core.github_client import github_get, get_token
from app.models.schemas import RepoSummary
from app.services.repo_service import fetch_user_repos, fetch_org_repos

router = APIRouter()


@router.get(
    "/me",
    response_model=list[RepoSummary],
    summary="List your repositories",
    description="Fetch all repositories belonging to the authenticated user.",
)
async def list_my_repos(
    sort: str = Query("updated", enum=["created", "updated", "pushed", "full_name"]),
    per_page: int = Query(30, ge=1, le=100),
    token: str = Depends(get_token),
):
    return await fetch_user_repos(token, sort=sort, per_page=per_page)


@router.get(
    "/{username}",
    response_model=list[RepoSummary],
    summary="List repositories for a user",
    description="Fetch public repositories for any GitHub username.",
)
async def list_user_repos(
    username: str,
    sort: str = Query("updated", enum=["created", "updated", "pushed", "full_name"]),
    per_page: int = Query(30, ge=1, le=100),
    token: str = Depends(get_token),
):
    return await fetch_user_repos(token, username=username, sort=sort, per_page=per_page)


@router.get(
    "/org/{org}",
    response_model=list[RepoSummary],
    summary="List repositories for an organization",
    description="Fetch repositories for a GitHub organization.",
)
async def list_org_repos(
    org: str,
    per_page: int = Query(30, ge=1, le=100),
    token: str = Depends(get_token),
):
    return await fetch_org_repos(token, org=org, per_page=per_page)
