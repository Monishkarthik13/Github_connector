# GitHub Cloud Connector

A clean, modular **FastAPI** service that connects to the GitHub API using a Personal Access Token (PAT). It exposes REST endpoints to fetch repositories, list/create issues, and browse commit history.

---

## Features

| Endpoint | Method | Description |
|---|---|---|
| `/auth/me` | GET | Verify token & get authenticated user |
| `/repos/me` | GET | List your repositories |
| `/repos/{username}` | GET | List a user's public repositories |
| `/repos/org/{org}` | GET | List an organization's repositories |
| `/issues/{owner}/{repo}` | GET | List issues in a repository |
| `/issues/{owner}/{repo}` | POST | Create an issue in a repository |
| `/commits/{owner}/{repo}` | GET | List commits in a repository |
| `/health` | GET | Health check |
| `/docs` | GET | Interactive Swagger UI |

---

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd github-connector
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and add your GitHub Personal Access Token:

```env
GITHUB_PAT=ghp_your_token_here
```

**Creating a PAT:**
1. Go to https://github.com/settings/tokens
2. Click **Generate new token (classic)**
3. Select scopes: `repo`, `read:user`, `read:org`
4. Copy the token into your `.env`

---

## Running the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

---

## API Usage

### Authentication

You can authenticate in two ways:

**Option A — `.env` file (default for development)**
Set `GITHUB_PAT` in your `.env` file. All requests will automatically use it.

**Option B — Per-request header (preferred for production/multi-user)**
Pass the token in every request:
```
Authorization: Bearer <your_github_pat>
```

---

### Example Requests

**Get your profile**
```bash
curl http://localhost:8000/auth/me \
  -H "Authorization: Bearer ghp_your_token"
```

**List your repos**
```bash
curl "http://localhost:8000/repos/me?sort=updated&per_page=10" \
  -H "Authorization: Bearer ghp_your_token"
```

**List issues**
```bash
curl "http://localhost:8000/issues/octocat/Hello-World?state=open" \
  -H "Authorization: Bearer ghp_your_token"
```

**Create an issue**
```bash
curl -X POST "http://localhost:8000/issues/your-username/your-repo" \
  -H "Authorization: Bearer ghp_your_token" \
  -H "Content-Type: application/json" \
  -d '{"title": "Bug: something is broken", "body": "Steps to reproduce...", "labels": ["bug"]}'
```

**List commits**
```bash
curl "http://localhost:8000/commits/torvalds/linux?per_page=5" \
  -H "Authorization: Bearer ghp_your_token"
```

---

## Interactive Docs

Open `http://localhost:8000/docs` in your browser for the full Swagger UI — you can authorize with your PAT and try every endpoint interactively.

---

## Project Structure

```
github-connector/
├── app/
│   ├── main.py                  # FastAPI app & middleware
│   ├── core/
│   │   ├── config.py            # Settings from environment
│   │   └── github_client.py     # HTTP client, auth, error handling
│   ├── routers/
│   │   ├── auth.py              # /auth endpoints
│   │   ├── repos.py             # /repos endpoints
│   │   ├── issues.py            # /issues endpoints
│   │   └── commits.py           # /commits endpoints
│   ├── services/
│   │   ├── repo_service.py      # Repo business logic
│   │   ├── issue_service.py     # Issue business logic
│   │   └── commit_service.py    # Commit business logic
│   └── models/
│       └── schemas.py           # Pydantic request/response models
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Security Notes

- **Never hardcode tokens** in source code
- The `.env` file is listed in `.gitignore` — it will not be committed
- For production, inject `GITHUB_PAT` via environment variables or a secrets manager (AWS Secrets Manager, HashiCorp Vault, etc.)
- Prefer per-request `Authorization` headers in multi-user or API gateway scenarios
