# DevSecOps SAST & DAST Lab

A local learning project demonstrating source-code analysis with SonarQube
and passive dynamic testing with OWASP ZAP.

## Components

- Flask application: `application/`
- SonarQube configuration: `sonarqube/`
- ZAP Automation Framework configuration and reports: `zap/`
- GitHub Actions workflows: `.github/workflows/`
- Docker Compose: local app, SonarQube, and optional ZAP runner

## Prerequisites

- Docker Engine and Docker Compose plugin
- Git
- A GitHub repository
- A SonarQube instance reachable by the machine running the scanner

## Start the local application and SonarQube

```bash
docker compose up -d --build
docker compose ps
curl http://localhost:5000/health
```

Open:
- Application: http://localhost:5000
- SonarQube: http://localhost:9000

The first SonarQube startup can take a few minutes. Complete the initial
admin password change, create a project with key `devsecops-sast-dast-lab`,
and create an analysis token.

## Run local SAST

On Linux, if Docker is using the host network:

```bash
export SONAR_TOKEN='YOUR_PROJECT_TOKEN'
docker run --rm --network host \
  -e SONAR_HOST_URL=http://localhost:9000 \
  -e SONAR_TOKEN="$SONAR_TOKEN" \
  -v "$PWD:/usr/src" \
  sonarsource/sonar-scanner-cli \
  -Dproject.settings=sonarqube/sonar-project.properties
```

The scanner must be able to reach the SonarQube server. Adapt networking
for Docker Desktop or remote SonarQube installations.

## Run local ZAP passive baseline/automation scan

```bash
mkdir -p zap/reports
docker compose --profile scan run --rm zap
```

The ZAP Automation Framework configuration crawls the local app and performs
passive analysis. Reports are written under `zap/reports/`.

Only scan systems you own or are explicitly authorized to test. The intentionally
insecure training example is not exposed by the Flask app.

## GitHub Actions configuration

### SAST

Add these repository settings:

- Actions secret `SONAR_TOKEN`: SonarQube analysis token
- Actions variable `SONAR_HOST_URL`: URL reachable from GitHub-hosted runners

A SonarQube server bound only to your laptop's localhost cannot be reached by
GitHub-hosted runners. Use an appropriately secured reachable server or a
self-hosted runner with network access.

### DAST

Add this repository variable:

- `STAGING_URL`: base URL of an authorized staging deployment, e.g.
  `https://staging.example.com`

The DAST workflow is manually triggered from the GitHub Actions tab. It runs
the ZAP baseline scan, which is passive; it is not an active penetration test.

## Training note

`application/src/vulnerable_example.py` contains an intentionally insecure SQL
query construction example for static-analysis learning. Do not use this pattern
in real applications. The safe parameterized example is in `database.py`.
