[![Dynamic DevOps Roadmap](https://img.shields.io/badge/Dynamic_DevOps_Roadmap-559e11?style=for-the-badge&logo=Vercel&logoColor=white)](https://devopsroadmap.io/getting-started/)
[![Community](https://img.shields.io/badge/Join_Community-%23FF6719?style=for-the-badge&logo=substack&logoColor=white)](https://newsletter.devopsroadmap.io/subscribe)
[![Telegram Group](https://img.shields.io/badge/Telegram_Group-%232ca5e0?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/DevOpsHive/985)
[![Fork on GitHub](https://img.shields.io/badge/Fork_On_GitHub-%2336465D?style=for-the-badge&logo=github&logoColor=white)](https://github.com/DevOpsHiveHQ/devops-hands-on-project-hivebox/fork)

# HiveBox - DevOps End-to-End Hands-On Project

<p align="center">
  <a href="https://devopsroadmap.io/projects/hivebox" style="display: block; padding: .5em 0; text-align: center;">
    <img alt="HiveBox - DevOps End-to-End Hands-On Project" border="0" width="90%" src="https://devopsroadmap.io/img/projects/hivebox-devops-end-to-end-project.png" />
  </a>
</p>

> [!CAUTION]
> **[Fork](https://github.com/DevOpsHiveHQ/devops-hands-on-project-hivebox/fork)** this repo, and create PRs in your fork, **NOT** in this repo!

> [!TIP]
> If you are looking for the full roadmap, including this project, go back to the [getting started](https://devopsroadmap.io/getting-started) page.

This repository is the starting point for [HiveBox](https://devopsroadmap.io/projects/hivebox/), the end-to-end hands-on project.

You can fork this repository and start implementing the [HiveBox](https://devopsroadmap.io/projects/hivebox/) project. HiveBox project follows the same Dynamic MVP-style mindset used in the [roadmap](https://devopsroadmap.io/).

The project aims to cover the whole Software Development Life Cycle (SDLC). That means each phase will cover all aspects of DevOps, such as planning, coding, containers, testing, continuous integration, continuous delivery, infrastructure, etc.

Happy DevOpsing ♾️

## Before you start

Here is a pre-start checklist:

- ⭐ <a target="_blank" href="https://github.com/DevOpsHiveHQ/dynamic-devops-roadmap">Star the **roadmap** repo</a> on GitHub for better visibility.
- ✉️ <a target="_blank" href="https://newsletter.devopsroadmap.io/subscribe">Join the community</a> for the project community activities, which include mentorship, job posting, online meetings, workshops, career tips and tricks, and more.
- 🌐 <a target="_blank" href="https://t.me/DevOpsHive/985">Join the Telegram group</a> for interactive communication.

## Preparation

- [Create GitHub account](https://docs.github.com/en/get-started/start-your-journey/creating-an-account-on-github) (if you don't have one), then [fork this repository](https://github.com/DevOpsHiveHQ/devops-hands-on-project-hivebox/fork) and start from there.
- [Create GitHub project board](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project) for this repository (use `Kanban` template).
- Each phase should be presented as a pull request against the `main` branch. Don’t push directly to the main branch!
- Document as you go. Always assume that someone else will read your project at any phase.
- You can get senseBox IDs by checking the [openSenseMap](https://opensensemap.org/) website. Use 3 senseBox IDs close to each other (you can use the following [5eba5fbad46fb8001b799786](https://opensensemap.org/explore/5eba5fbad46fb8001b799786), [5c21ff8f919bf8001adf2488](https://opensensemap.org/explore/5c21ff8f919bf8001adf2488), and [5ade1acf223bd80019a1011c](https://opensensemap.org/explore/5ade1acf223bd80019a1011c)). Just copy the IDs, you will need them in the next steps.

<br/>
<p align="center">
  <a href="https://devopsroadmap.io/projects/hivebox/" imageanchor="1">
    <img src="https://img.shields.io/badge/Get_Started_Now-559e11?style=for-the-badge&logo=Vercel&logoColor=white" />
  </a><br/>
</p>

---

## Implementation

### Phase 1 - Kickoff and preparation

Goal: Set up the project the right way before writing code.

Method: Kanban. Board: PASTE YOUR HIVEBOX BOARD LINK HERE
Columns: Backlog, Todo, In Progress, In Review, Done

senseBox IDs from openSenseMap:
- 5eba5fbad46fb8001b799786
- 5c21ff8f919bf8001adf2488
- 5ade1acf223bd80019a1011c

Rules:
- One phase, one pull request against main
- Never push directly to main
- Document as I go

### Phase 2 - Basics, DevOps Core

Goal: A versioned app in Docker that prints its version.

App: app.py, version v0.0.1, Semantic Versioning.
Run locally:
  python3 app.py
Expected output:
  0.0.1

Docker:
  docker build -t hivebox:0.0.1 .
  docker run --rm hivebox:0.0.1
Expected output:
  0.0.1

Files:
- app.py prints the current version and exits
- Dockerfile uses python:3.12-slim, copies app.py to /app, runs python app.py

### Phase 3 - Start, Laying the Base

Goal: A real API with tests and CI.

Stack: Python, FastAPI, Uvicorn, Docker, GitHub Actions.
Version: v0.1.0

Endpoints:
- GET /version returns the version of the deployed app.
  Example: {"version":"0.1.0"}
- GET /temperature returns the current average temperature in °C
  from the 3 senseBoxes, using only measurements no older than 1 hour.
  Example: {"temperature":3.53,"unit":"°C","sensors":3}
  If no senseBox has fresh data, it returns 503.

senseBox IDs:
- 5eba5fbad46fb8001b799786
- 5c21ff8f919bf8001adf2488
- 5ade1acf223bd80019a1011c
Data source: openSenseMap API, https://api.opensensemap.org/boxes/<senseBoxId>

Run locally:
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
  uvicorn app:app --reload
Then:
  curl http://127.0.0.1:8000/version
  curl http://127.0.0.1:8000/temperature

Run with Docker:
  docker build -t hivebox:0.1.0 .
  docker run --rm -p 8000:8000 hivebox:0.1.0
Then the same two curl commands above.

Tests:
  pytest -v
Tests cover /version, the /temperature average, and the
no-fresh-data case. External senseBox calls are faked in tests,
so tests do not depend on live sensors.

CI, GitHub Actions (.github/workflows/ci.yml):
- Hadolint lints the Dockerfile
- Pylint lints app.py and test_app.py
- pytest runs the unit tests
- Docker image is built
- Container is started and CI calls /version,
  checking it returns 0.1.0

Commits follow Conventional Commits, for example:
  feat: add Phase 3 API with tests and CI
