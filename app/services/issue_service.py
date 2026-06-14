from app.core.github_client import github_get, github_post
from app.models.schemas import CreateIssueRequest, IssueSummary


def _parse_issue(i: dict) -> IssueSummary:
    return IssueSummary(
        id=i["id"],
        number=i["number"],
        title=i["title"],
        state=i["state"],
        html_url=i["html_url"],
        user_login=i["user"]["login"],
        created_at=i["created_at"],
        updated_at=i["updated_at"],
        body=i.get("body"),
        labels=[label["name"] for label in i.get("labels", [])],
    )


async def list_repo_issues(
    token: str,
    owner: str,
    repo: str,
    state: str = "open",
    per_page: int = 30,
) -> list[IssueSummary]:
    data = await github_get(
        f"/repos/{owner}/{repo}/issues",
        token,
        params={"state": state, "per_page": per_page},
    )
    # GitHub issues endpoint also returns pull requests; filter them out
    return [_parse_issue(i) for i in data if "pull_request" not in i]


async def create_repo_issue(
    token: str,
    owner: str,
    repo: str,
    payload: CreateIssueRequest,
) -> IssueSummary:
    body = {"title": payload.title}
    if payload.body:
        body["body"] = payload.body
    if payload.labels:
        body["labels"] = payload.labels
    if payload.assignees:
        body["assignees"] = payload.assignees

    data = await github_post(f"/repos/{owner}/{repo}/issues", token, payload=body)
    return _parse_issue(data)
