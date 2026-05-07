# Project Documentation: python-joke-docker

## 1. Project Overview

`python-joke-docker` is a simple Python-based console application that fetches a random **programming joke** from a public API and prints it to the terminal.  
The project is containerized with Docker to support consistent execution across environments.

---

## 2. Business Purpose

This project demonstrates:

- Basic API integration in Python
- Modular code organization
- Dependency management with `requirements.txt`
- Containerization using Docker and Docker Compose

It is suitable as a starter project for learning Python service packaging and lightweight container deployment.

---

## 3. Technology Stack

- **Language:** Python 3
- **HTTP Client:** `requests==2.31.0`
- **Container Runtime:** Docker
- **Container Orchestration (local):** Docker Compose

---

## 4. Repository Structure

```text
python-joke-docker/
├── main.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
└── another/
    └── next.py
```

---

## 5. Component Breakdown

### 5.1 `main.py`

Entry point of the application.

- Imports `get_joke()` from `another/next.py`
- Prints greeting text and section headers
- Calls `get_joke()` and prints returned joke content

### 5.2 `another/next.py`

Contains core joke-fetching logic.

- Sends GET request to:  
  `https://official-joke-api.appspot.com/jokes/programming/random`
- On HTTP 200:
  - Parses JSON response
  - Extracts `setup` and `punchline`
  - Returns formatted joke text
- On non-200 status:
  - Returns fallback string: `"Couldn't fetch a joke today!"`

### 5.3 `requirements.txt`

Pins Python dependency:

- `requests==2.31.0`

### 5.4 `Dockerfile`

Defines application image build:

1. Uses `python:3.9-slim`
2. Sets work directory to `/app`
3. Copies `requirements.txt`
4. Installs dependencies
5. Copies project files
6. Runs `python main.py`

### 5.5 `docker-compose.yml`

Defines one service:

- `joke-script`
  - Build context: current directory
  - Mounts project directory to `/app` in container

---

## 6. Execution Flow

1. User runs app (`python main.py`) or container.
2. `main.py` invokes `get_joke()`.
3. `get_joke()` calls external joke API.
4. API response is parsed.
5. Joke is printed to terminal.

---

## 7. How to Run

### 7.1 Local Execution

```bash
pip install -r requirements.txt
python main.py
```

### 7.2 Docker Execution

```bash
docker build -t joke-dock .
docker run --rm joke-dock
```

### 7.3 Docker Compose Execution

```bash
docker compose up --build
```

---

## 8. Observed Runtime Behavior

During validation in a restricted environment, the API host could not be resolved (DNS/network limitation), and application execution failed with a connection exception.

Current implementation handles non-200 HTTP status codes but does **not** handle network-level exceptions (e.g., DNS failure, timeout, connection error) with a `try/except` block.

---

## 9. Operational Considerations

- Requires internet access to reach the external joke API.
- Output changes each run due to random API response.
- No retry logic currently implemented.
- As of the current version, no automated tests are included in the repository.

---

## 10. Security and Reliability Notes

- No secrets or credentials are stored in source code.
- Dependency is version-pinned, which improves reproducibility.
- Reliability can be improved by handling `requests` exceptions and adding request timeout values.

---

## 11. Suggested Improvements (Future Scope)

1. Add exception handling for network failures.
2. Add request timeout and optional retry policy.
3. Add unit tests for joke formatting and error paths.
4. Add CI workflow for automated validation.
5. Add configurable joke category or API endpoint.

---

## 12. Conclusion

`python-joke-docker` is a clean, beginner-friendly Python + Docker project that demonstrates API consumption and containerized execution.  
It is appropriate for learning and demonstration purposes, with clear opportunities for production-hardening around error handling and automated testing.
