## Run locally
    uv sync          # install dependencies from uv.lock
    cp .env.example .env
    uv run --env-file .env app.py.
    # open http://localhost:8080
