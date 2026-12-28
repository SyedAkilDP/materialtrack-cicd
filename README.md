## Manual PR Demonstration

Controlled feature-to-development promotion.

# MaterialTrack — CI/CD Practice

Material inventory validation for an engineering/construction site, using synthetic sample data. An independent practice project, not an L&T internal application.

## Business logic

Given a list of records with `id`, `material`, `quantity` and `minimum_stock`, return counts and record-level statuses: Sufficient Stock, Low Stock, Invalid, and Duplicate. Each record receives exactly one status; a valid material's normalized ID may occur only once.

## Technology

Python 3.13, Flask, Gunicorn, Ruff, Pytest, Docker, Trivy, GitHub Actions, GitHub Container Registry, and Render.

## Run locally

PowerShell (inside the project and activated virtual environment):

```powershell
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m pytest -v
python -m app.main
```

Dashboard: http://127.0.0.1:5003/dashboard

## API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Application information |
| GET | /health | Readiness |
| GET | /version | Commit and release build identity |
| GET | /dashboard | Inventory dashboard |
| GET | /sample | Five synthetic records |
| POST | /validate | Validate an array of inventory records |

## Branches and pipeline

`feature/* → dev → test → production`, using pull requests and required checks. The workflow defines three dependent jobs: CI, verification, and CD. Only production may publish and deploy. Dev/test are validation branches, not hosted services. Deployment is disabled until the Render integration is configured. 

- [Architecture and every pipeline step](docs/architecture.md)
- [Branch strategy and approval flow diagram](docs/branching-strategy.md)
- [Deployment configuration and demonstration](docs/deployment-guide.md)

## Author

Syed Akil Mohammed — individual CI/CD practice project.


## Live production service

- [MaterialTrack dashboard](https://materialtrack-cicd.onrender.com/dashboard)
- [Health check](https://materialtrack-cicd.onrender.com/health)
- [Release identity](https://materialtrack-cicd.onrender.com/version)

The free-tier Render deployment serves synthetic inventory data. Production releases require the GitHub environment approval gate.
