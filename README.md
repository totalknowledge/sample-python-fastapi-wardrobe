# FastAPI User Management API

## Synopsis

This application provides a RESTful API for user management, utilizing FastAPI with Wardrobe for data persistence. It stores user records in the `user` drawer via `wardrobe-client` and `wardrobe-embedded` (`0.26.1211`), supporting creating, reading, updating, and deleting user information. User IDs are string record identifiers (`_id`, referenced by `@user:<id>` pointers). The API is documented and can be interacted with via Swagger UI and ReDoc.

## Minimum Python Version

- Python 3.10 or higher

## Configuration

- `WARDROBE_TARGET`: Local embedded directory path or remote URI. Defaults to `./data/wardrobe` (resolved relative to `app/`, i.e. `app/data/wardrobe/`, which is gitignored) when unset or empty. Remote targets support `wardrobe://host:24842` (mTLS TCP) and `wardrobe+unix:///path.sock` (Unix socket).
- `WARDROBE_PROFILE`: Optional path to a `profile.toml` client certificate profile for remote TCP connections. Do not set for local paths or Unix sockets.

## Quick Start

Modern Linux distributions block global `pip install` with `error: externally-managed-environment` (PEP 668). Install dependencies inside a virtual environment (`.venv` is already gitignored).

### Linux / macOS

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
./start_service.sh
```

Or run without activating the virtual environment:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cd app && ../.venv/bin/uvicorn main:app --reload
```

### Windows (Command Prompt)

```bat
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
start_service.bat
```

### Windows (Git Bash)

```sh
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
./start_service.sh
```

### Connecting to a Remote Wardrobe Server

```sh
WARDROBE_TARGET="wardrobe://127.0.0.1:24842" \
WARDROBE_PROFILE="./profiles/adminuser/profile.toml" \
./start_service.sh
```

The `--reload` option is recommended during development for automatic reloading on code changes and can be removed for production.

## Accessing API Documentation

- **Swagger UI**: Interact with the API by visiting [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).
- **ReDoc**: View the API documentation at [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc).
