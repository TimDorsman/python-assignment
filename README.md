# Notes API – FastAPI

A small FastAPI service for creating and managing notes using in-memory storage.
Uvicorn

## Requirements

- Python 3.11+
- FastAPI
- Uvicorn

## Installation

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install fastapi uvicorn
uvicorn main:app --reload
```

## Endpoints

- `POST /notes` - create a new note
- `GET /notes` - return all notes
- `GET /notes/{id}` - return one note by id
- `DELETE /notes/{id}` - delete one note by id

OpenAPI documentation can be found here to find out how to use the endpoints: /docs

## HTTP behavior

- `201 Created` on successful `POST /notes`
- `404 Not Found` when note id does not exist (`GET /notes/{id}`, `DELETE /notes/{id}`)
- `422 Unprocessable Entity` for request validation errors (FastAPI/Pydantic default)

## Architecture

### .venv

Encapsulates the dependencies to this specific project. Without this, the dependencies can be/are shared between other other python projects.

### Schemas

Schemas define the expected structure of note data for API requests and responses.
They act as DTOs (Data Transfer Objects) by validating the input and output data between layers.

### Repositories

Repositories sit between the persistence layer and the service layer. Their goal is to abstract the persistence mechanism (in this case, in-memory storage).

### Services

Services sit between the route and the repository. They contain the business and domain logic. They make sure that what is being passed to the repository is correct and allowed according to the application rules

### Routers

Routers define the API endpoints and handle HTTP-specific concerns such as request mapping, status codes, and error responses.
They delegate business logic to the service layer.

### Data flow (visualization)

`Router -> Service -> Repository -> Persistence Layer (in-memory storage)`

In the routers the 'database' is passed to the repository and the repository passed to the service.
This is to prevent them from being tightly coupled (Dependency inversion principle)
