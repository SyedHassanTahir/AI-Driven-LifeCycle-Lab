# AI-Driven-LifeCycle-Lab
# AI-Driven SDLC Workshop: Python Edition

This repository is a hands-on, Python-only implementation of the GitHub + GitHub Copilot governance workflow. It contains a minimal Flask Task Management API and no .NET code.

## Requirements

- Python 3.12+
- Git
- GitHub and GitHub Copilot Free
- VS Code

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v
python scripts\validate_story.py
```

## Run the API

```powershell
python app.py
```

Endpoints:

- `GET /health`
- `GET /tasks`
- `GET /tasks?priority=High`
- `POST /tasks`
- `PATCH /tasks/<id>`
- `POST /tasks/<id>/complete`

Example:

```powershell
curl -X POST http://127.0.0.1:5000/tasks -H "Content-Type: application/json" -d "{\"title\":\"Prepare workshop\",\"priority\":\"High\"}"
curl "http://127.0.0.1:5000/tasks?priority=High"
```

## Governance flow

1. Review `.github/copilot-instructions.md`.
2. Use `.github/prompts/refine-story.prompt.md`.
3. Human stakeholders approve acceptance criteria.
4. Record implementation approval in `governance/story.json`.
5. Run `python scripts/validate_story.py`.
6. Implement and test only approved behavior.
7. Open a pull request; review findings and merge manually.

The second workshop challenge is represented by `governance/issue-2-story.json`.

## Quality gates

GitHub Actions validates both stories before running the Python test suite. The governance JSON is a workshop demonstration only; anyone with repository write access can change it. Production approvals need verified identities and protected branches.