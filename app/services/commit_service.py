from typing import Optional
from app.core.github_client import github_get
from app.models.schemas import CommitSummary


def _parse_commit(c: dict) -> CommitSummary:
    commit = c["commit"]
    author = commit.get("author") or {}
    return CommitSummary(
        sha=c["sha"],
        message=commit["message"].split("\n")[0],   # first line only
        author_name=author.get("name", "Unknown"),
        author_email=author.get("email", ""),
        date=author.get("date", ""),
        html_url=c["html_url"],
    )


async def fetch_repo_commits(
    token: str,
    owner: str,
    repo: str,
    branch: Optional[str] = None,
    author: Optional[str] = None,
    per_page: int = 30,
) -> list[CommitSummary]:
    params: dict = {"per_page": per_page}
    if branch:
        params["sha"] = branch
    if author:
        params["author"] = author

    data = await github_get(f"/repos/{owner}/{repo}/commits", token, params=params)
    return [_parse_commit(c) for c in data]
