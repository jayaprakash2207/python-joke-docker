# Joke Dock

Joke Dock is a small Python app that fetches a random programming joke from a public API and prints it to the console. It can be run directly with Python or packaged with Docker.

## What it does

- Calls the Official Joke API for a random programming joke
- Prints the joke setup and punchline in the terminal
- Runs cleanly in a lightweight Python Docker container

## Project Structure

```text
.
├── Dockerfile
├── docker-compose.yml
├── main.py
├── requirements.txt
└── another/
    └── next.py
```

## Requirements

- Python 3.9 or newer
- `pip`
- Docker and Docker Compose, if you want to run it in a container

## Local Setup

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python main.py
```

## Docker Setup

Build the image:

```bash
docker build -t joke-dock .
```

Run the container:

```bash
docker run --rm joke-dock
```

If you prefer Docker Compose:

```bash
docker compose up --build
```

## Example Output

```text
hello world from main
------------------------------
Here is a joke from next.py:
Why do programmers prefer dark mode?
... Because light attracts bugs.
```

## Notes

- The joke content comes from a third-party API, so the exact output changes each time.
- If the API request fails, the app prints a fallback message instead.

## Repository Name

Suggested GitHub repository name: `joke-dock`