from pydantic import BaseModel, Field
from typing import Optional


# ── Repos ──────────────────────────────────────────────────────────────────

class RepoSummary(BaseModel):
    id: int
    name: str
    full_name: str
    private: bool
    html_url: str
    description: Optional[str]
    language: Optional[str]
    stargazers_count: int
    forks_count: int
    open_issues_count: int
    updated_at: str


# ── Issues ─────────────────────────────────────────────────────────────────

class CreateIssueRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=256, description="Issue title")
    body: Optional[str] = Field(None, description="Issue body / description")
    labels: Optional[list[str]] = Field(default_factory=list, description="Labels to attach")
    assignees: Optional[list[str]] = Field(default_factory=list, description="GitHub usernames to assign")


class IssueSummary(BaseModel):
    id: int
    number: int
    title: str
    state: str
    html_url: str
    user_login: str
    created_at: str
    updated_at: str
    body: Optional[str]
    labels: list[str]


# ── Commits ────────────────────────────────────────────────────────────────

class CommitSummary(BaseModel):
    sha: str
    message: str
    author_name: str
    author_email: str
    date: str
    html_url: str


# ── Auth ───────────────────────────────────────────────────────────────────

class AuthenticatedUser(BaseModel):
    login: str
    name: Optional[str]
    email: Optional[str]
    avatar_url: str
    html_url: str
    public_repos: int
    followers: int
    following: int
