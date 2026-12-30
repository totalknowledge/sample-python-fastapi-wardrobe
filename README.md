# FastAPI User Management API

## Synopsis

This application provides a RESTful API for user management, utilizing FastAPI with Wardrobe for data persistence. It stores user records in the `user` drawer via `wardrobe-client` and `wardrobe-embedded` (`0.26.1211`), supporting creating, reading, updating, and deleting user information. User IDs are string record identifiers (`_id`, referenced by `@user:<id>` pointers). The API is documented and can be interacted with via Swagger UI and ReDoc.

## Minimum Python Version

- Python 3.10 or higher

## Configuration

- `WARDROBE_TARGET`: Local embedded directory path or remote URI (default: `./data/wardrobe`). Remote targets support `wardrobe://host:24842` (mTLS TCP) and `wardrobe+unix:///path.sock` (Unix socket).
- `WARDROBE_PROFILE`: Optional path to a `profile.toml` client certificate profile for remote TCP connections. Do not set for local paths or Unix sockets.

## Installation

Install the required dependencies using pip:

``` pip install -r requirements.txt ```


## Starting the API

Launch the API server with the following command:

``` ./start_service.sh ```

or on Windows

``` start_service.bat ```


The `--reload` option is recommended during development for automatic reloading on code changes but can be removed for production.

## Accessing API Documentation

- **Swagger UI**: Interact with the API by visiting [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).
- **ReDoc**: View the API documentation at [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc).
