from app.core.github_client import github_get
from app.models.schemas import RepoSummary


def _parse_repo(r: dict) -> RepoSummary:
    return RepoSummary(
        id=r["id"],
        name=r["name"],
        full_name=r["full_name"],
        private=r["private"],
        html_url=r["html_url"],
        description=r.get("description"),
        language=r.get("language"),
        stargazers_count=r["stargazers_count"],
        forks_count=r["forks_count"],
        open_issues_count=r["open_issues_count"],
        updated_at=r["updated_at"],
    )


async def fetch_user_repos(
    token: str,
    username: str | None = None,
    sort: str = "updated",
    per_page: int = 30,
) -> list[RepoSummary]:
    path = f"/users/{username}/repos" if username else "/user/repos"
    data = await github_get(path, token, params={"sort": sort, "per_page": per_page})
    return [_parse_repo(r) for r in data]


async def fetch_org_repos(
    token: str,
    org: str,
    per_page: int = 30,
) -> list[RepoSummary]:
    data = await github_get(f"/orgs/{org}/repos", token, params={"per_page": per_page})
    return [_parse_repo(r) for r in data]
