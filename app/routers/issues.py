from fastapi import APIRouter, Depends, Query
from app.core.github_client import get_token
from app.models.schemas import CreateIssueRequest, IssueSummary
from app.services.issue_service import list_repo_issues, create_repo_issue

router = APIRouter()


@router.get(
    "/{owner}/{repo}",
    response_model=list[IssueSummary],
    summary="List issues in a repository",
    description="Retrieve open (or all) issues from a given repository.",
)
async def list_issues(
    owner: str,
    repo: str,
    state: str = Query("open", enum=["open", "closed", "all"]),
    per_page: int = Query(30, ge=1, le=100),
    token: str = Depends(get_token),
):
    return await list_repo_issues(token, owner=owner, repo=repo, state=state, per_page=per_page)


@router.post(
    "/{owner}/{repo}",
    response_model=IssueSummary,
    status_code=201,
    summary="Create an issue",
    description="Open a new issue in the specified repository.",
)
async def create_issue(
    owner: str,
    repo: str,
    body: CreateIssueRequest,
    token: str = Depends(get_token),
):
    return await create_repo_issue(token, owner=owner, repo=repo, payload=body)
