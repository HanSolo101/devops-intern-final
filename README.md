# DevOps Intern Final Assessment

![DevOps CI Pipeline](https://github.com/candidate/devops-intern-final/actions/workflows/ci.yml/badge.svg)

**Author:** DevOps Candidate  
**Date:** August 18, 2026  
**Repository:** `devops-intern-final`  
**Description:** End-to-end DevOps pipeline workflow encompassing Linux scripting, Docker containerization, GitHub Actions CI/CD, HashiCorp Nomad job orchestration, Grafana Loki log monitoring, and MLflow experiment tracking (Extra Credit).

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Step 1: Git & GitHub Setup](#step-1-git--github-setup)
3. [Step 2: Linux & Scripting Basics](#step-2-linux--scripting-basics)
4. [Step 3: Docker Basics](#step-3-docker-basics)
5. [Step 4: CI/CD with GitHub Actions](#step-4-cicd-with-github-actions)
6. [Step 5: Job Deployment with Nomad](#step-5-job-deployment-with-nomad)
7. [Step 6: Monitoring with Grafana Loki](#step-6-monitoring-with-grafana-loki)
8. [Step 7: Extra Credit (MLflow Tracking)](#step-7-extra-credit-mlflow-tracking)
9. [Repository Structure](#repository-structure)

---

## Project Overview

This repository demonstrates a complete open-source DevOps workflow. Each stage builds upon the previous one to simulate a production-ready application lifecycle:
- **Application**: Simple Python application (`hello.py`) printing `"Hello, DevOps!"`.
- **Automation Scripting**: Shell script (`scripts/sysinfo.sh`) gathering system diagnostics.
- **Containerization**: OCI-compliant Docker container packaging `hello.py`.
- **Continuous Integration**: GitHub Actions automated testing and container build workflow.
- **Orchestration**: HashiCorp Nomad job definition running containerized services with minimal resource allocation.
- **Log Aggregation**: Grafana Loki & Promtail centralized logging architecture.
- **MLOps**: MLflow tracking integration for machine learning parameters and metrics.

---

## Step 1: Git & GitHub Setup

- **Repository Initialized**: `devops-intern-final`
- **Application Entry Point**: [`hello.py`](file:///c:/Users/unix/Desktop/devops-intern-final/hello.py)

### How to Run Locally

```bash
python hello.py
```

### Expected Output
```text
Hello, DevOps!
```

---

## Step 2: Linux & Scripting Basics

Located in [`scripts/sysinfo.sh`](file:///c:/Users/unix/Desktop/devops-intern-final/scripts/sysinfo.sh). The shell script inspects key system metrics:
- **Current User**: `whoami`
- **Current Date/Time**: `date`
- **Disk Usage**: `df -h`

### How to Run

```bash
# Make script executable
chmod +x scripts/sysinfo.sh

# Execute script
./scripts/sysinfo.sh
```

### Sample Output

```text
==========================================
          SYSTEM INFORMATION              
==========================================

[1] Current User:
devops-user

[2] Current Date & Time:
Tue Aug 18 22:46:27 UTC 2026

[3] Disk Usage Summary (df -h):
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        50G   12G   36G  25% /
tmpfs           3.9G     0  3.9G   0% /dev/shm
==========================================
          END OF SYSINFO REPORT           
==========================================
```

---

## Step 3: Docker Basics

The application is containerized using the official [`Dockerfile`](file:///c:/Users/unix/Desktop/devops-intern-final/Dockerfile) based on `python:3.11-slim`.

### How to Build & Run Container

```bash
# 1. Build Docker Image
docker build -t hello-devops:latest .

# 2. Run Docker Container
docker run --rm hello-devops:latest
```

### Proof Container Works

```text
$ docker run --rm hello-devops:latest
Hello, DevOps!
```

---

## Step 4: CI/CD with GitHub Actions

The pipeline is defined in [`.github/workflows/ci.yml`](file:///c:/Users/unix/Desktop/devops-intern-final/.github/workflows/ci.yml). It automatically triggers on `push` and `pull_request` events to `main` or `master` branches.

### Pipeline Stages
1. **Source Checkout**: Clones the repo onto the `ubuntu-latest` runner.
2. **Python Environment**: Configures Python 3.11.
3. **Application Test**: Executes `python hello.py`.
4. **Shell Script Validation**: Grants permissions and runs `./scripts/sysinfo.sh`.
5. **Docker Build & Run**: Validates Docker image assembly and container execution.

### Status Badge
The workflow status badge is displayed at the top of this README:
```markdown
![DevOps CI Pipeline](https://github.com/<username>/devops-intern-final/actions/workflows/ci.yml/badge.svg)
```

---

## Step 5: Job Deployment with Nomad

HashiCorp Nomad specification is provided in [`nomad/hello.nomad`](file:///c:/Users/unix/Desktop/devops-intern-final/nomad/hello.nomad).

### Job Configuration Highlights
- **Job Type**: `service`
- **Driver**: `docker`
- **Allocated Resources**:
  - CPU: `100 MHz`
  - Memory: `128 MB`

### How to Run with Nomad

```bash
# 1. Start Nomad Dev Agent (if running locally)
nomad agent -dev

# 2. Validate Job File Syntax
nomad job validate nomad/hello.nomad

# 3. Plan & Run the Nomad Job
nomad job run nomad/hello.nomad

# 4. Check Job Status
nomad job status hello-devops
```

---

## Step 6: Monitoring with Grafana Loki

Full setup details, configurations, and queries are documented in [`monitoring/loki_setup.txt`](file:///c:/Users/unix/Desktop/devops-intern-final/monitoring/loki_setup.txt) and [`monitoring/promtail-config.yml`](file:///c:/Users/unix/Desktop/devops-intern-final/monitoring/promtail-config.yml).

### Quick Setup Commands

```bash
# 1. Run Loki
docker run -d --name loki -p 3100:3100 grafana/loki:2.9.2

# 2. Run Promtail log collector
docker run -d --name promtail \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v $(pwd)/monitoring/promtail-config.yml:/etc/promtail/config.yml \
  --link loki:loki \
  grafana/promtail:2.9.2 -config.file=/etc/promtail/config.yml
```

### Viewing Logs (Command Examples)

**Via Loki API / curl**:
```bash
curl -G -s "http://localhost:3100/loki/api/v1/query_range" \
  --data-urlencode 'query={container="hello-devops"}' | jq .
```

**Via LogCLI**:
```bash
export LOKI_ADDR=http://localhost:3100
logcli query '{container=~".*hello.*"}'
```

---

## Step 7: Extra Credit (MLflow Tracking)

Extra credit MLOps tracking code and instructions reside in the [`mlflow/`](file:///c:/Users/unix/Desktop/devops-intern-final/mlflow/) directory.

### How to Run MLflow Experiment

```bash
# Install MLflow
pip install mlflow

# Run experiment script
python mlflow/log_experiment.py

# Launch MLflow UI
mlflow ui
```
Access dashboard at `http://localhost:5000`.

---

## Repository Structure

```text
devops-intern-final/
├── README.md                     # Main documentation & run guide
├── hello.py                      # Core Python application
├── Dockerfile                    # Containerization manifest
├── scripts/
│   └── sysinfo.sh                # Executable Linux system information script
├── .github/
│   └── workflows/
│       └── ci.yml                # GitHub Actions CI pipeline
├── nomad/
│   └── hello.nomad               # Nomad service job specification
├── monitoring/
│   ├── loki_setup.txt            # Grafana Loki & Promtail monitoring setup notes
│   └── promtail-config.yml       # Promtail log shipping configuration
└── mlflow/                       # Extra Credit: MLOps experiment tracking
    ├── log_experiment.py         # MLflow tracking script (params, metrics, artifacts)
    └── README.md                 # MLflow instructions guide
```
