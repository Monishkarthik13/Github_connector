from fastapi import APIRouter, Depends, Query
from typing import Optional
from app.core.github_client import get_token
from app.models.schemas import CommitSummary
from app.services.commit_service import fetch_repo_commits

router = APIRouter()


@router.get(
    "/{owner}/{repo}",
    response_model=list[CommitSummary],
    summary="List commits in a repository",
    description="Fetch commit history for a repository, with optional branch/author filters.",
)
async def list_commits(
    owner: str,
    repo: str,
    branch: Optional[str] = Query(None, description="Branch name (defaults to repo default branch)"),
    author: Optional[str] = Query(None, description="Filter by GitHub username or email"),
    per_page: int = Query(30, ge=1, le=100),
    token: str = Depends(get_token),
):
    return await fetch_repo_commits(
        token,
        owner=owner,
        repo=repo,
        branch=branch,
        author=author,
        per_page=per_page,
    )
