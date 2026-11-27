# Task Manager API

A RESTful Task Management API built using **Django, Django REST Framework, and PostgreSQL**. The application supports task CRUD operations, nested subtasks, natural-language task creation, automatic task breakdown, filtering, searching, ordering, pagination, and idempotent requests.

## Features

- **Task CRUD:** Create, retrieve, update, and delete tasks.
- **Subtasks:** Organize tasks using parent-child relationships.
- **Cascade Deletion:** Deleting a parent task also deletes its subtasks.
- **Natural Language Processing:** Create tasks using text instructions and relative dates.
- **Task Breakdown:** Generate subtasks for existing tasks.
- **Filtering:** Filter tasks by priority, completion status, and parent task.
- **Search:** Search task titles and descriptions.
- **Ordering:** Sort tasks by creation date, due date, priority, and title.
- **Pagination:** Paginated API responses.
- **Idempotency:** Prevent duplicate task creation using the `Idempotency-Key` header.
- **Error Handling:** Consistent JSON error responses.
- **API Documentation:** Interactive Swagger UI and ReDoc documentation.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Backend framework |
| Django REST Framework | REST API development |
| PostgreSQL | Database |
| Docker | Database containerization |
| django-filter | Filtering |
| drf-spectacular | OpenAPI documentation |

## Project Structure

```text
taskManager/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── parser.py
│   ├── services.py
│   ├── exceptions.py
│   └── tests.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd taskManager
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Start a PostgreSQL database using Docker:

```bash
docker run --name taskmanager_db \
  -e POSTGRES_DB=taskmanager \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=YOUR_DB_PASSWORD \
  -p 5434:5432 \
  -d postgres:16
```

Configure your Django database settings with the same database name, username, password, and host port.

### 5. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an admin user

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Endpoints

Base URL: `/api/tasks/`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/` | List all tasks |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/{id}/` | Retrieve a task |
| PUT | `/api/tasks/{id}/` | Update a task |
| PATCH | `/api/tasks/{id}/` | Partially update a task |
| DELETE | `/api/tasks/{id}/` | Delete a task |
| POST | `/api/tasks/from-text/` | Create task from natural language |
| POST | `/api/tasks/{id}/breakdown/` | Generate subtasks |

## Filtering, Searching and Ordering

### Filtering

```http
GET /api/tasks/?priority=high
GET /api/tasks/?completed=true
```

### Searching

```http
GET /api/tasks/?search=django
```

### Ordering

```http
GET /api/tasks/?ordering=-created_at
```

### Pagination

```http
GET /api/tasks/?page=2
```

## Idempotency

Include an `Idempotency-Key` header when creating a task:

```http
Idempotency-Key: unique-request-001
```

Submitting the same request with the same key returns the stored response instead of creating a duplicate task. Reusing the key with a different request body returns HTTP 422.

**Note:** The current in-memory implementation is intended for development and does not persist keys across server restarts or multiple worker processes.

## API Documentation

Interactive API documentation is available through:

- Swagger UI: `/api/docs/`
- ReDoc: `/api/redoc/`
- OpenAPI Schema: `/api/schema/`

## Running Tests

Run the automated test suite:

```bash
python manage.py test tasks
```

Run Django system checks:

```bash
python manage.py check
```

## Error Response Format

The API uses a consistent JSON structure for handled errors:

```json
{
    "success": false,
    "status_code": 400,
    "message": "Validation failed",
    "errors": {
        "priority": ["Invalid priority."]
    }
}
```

## Future Improvements

- Replace the rule-based natural-language parser with an LLM.
- Add user authentication and task ownership.
- Introduce persistent idempotency storage using Redis or PostgreSQL.
- Add advanced recurring task management.
- Expand automated test coverage.

## Author

**Harsh Rathi**

GitHub: https://github.com/HARSH-RATHI

LinkedIn: https://www.linkedin.com/in/harsh-rathi-7b4a13319/
