# FastAPI Project

This is a FastAPI project that serves as a template for building web applications using the FastAPI framework.

## Project Structure

```
fastapi-project
├── app
│   ├── main.py              # Entry point of the FastAPI application
│   ├── api
│   │   └── routes.py        # API routes definition
│   ├── models
│   │   └── models.py        # SQLAlchemy ORM models
│   ├── schemas
│   │   └── schemas.py       # Pydantic schemas for data validation
│   ├── containers.py        # Dependency Injector container setup
│   ├── db.py                # Database connection and session management
│   └── auth.py              # OAuth2 authentication logic
├── public
│   └── screenshot           # Screenshots for documentation
│       ├── invalid_get_data.png
│       ├── invalid_token.png
│       ├── true_get_data_log.png
│       └── true_get_data_pg.png
|       └── true_get_data.png
|       └── true_post_data.png
|       └── true_token.png
├── requirements.txt         # Project dependencies
├── README.md                # Project documentation
└── .env                     # Environment variables
```

## Screenshots

### POSTMAN - Obtain Access Token

![POSTMAN Token](public/screenshot/true_token.png)

### POSTMAN - Invalid Access Token

![POSTMAN Token](public/screenshot/invalid_token.png)

### POSTMAN - Test POST Endpoint

![POSTMAN POST](public/screenshot/true_post_data.png)

### POSTMAN - Invalid Test GET Endpoint

![POSTMAN GET](public/screenshot/invalid_get_data.png)

### POSTMAN - Test GET Endpoint

![POSTMAN GET](public/screenshot/true_get_data.png)

### POSTMAN - PostgreSQL Table Data

![POSTMAN GET](public/screenshot/true_get_data_pg.png)

### POSTMAN - PostgreSQL Table Data Log

![POSTMAN GET](public/screenshot/true_get_data_log.png)

## Features

- **FastAPI**: High-performance Python web framework for building APIs.
- **Pydantic**: Data validation and parsing for requests and responses.
- **Dependency Injector**: Dependency injection for managing application components.
- **SQLAlchemy**: ORM for interacting with relational databases (PostgreSQL, SQLite, etc.).
- **OAuth2 Authentication**: Secure endpoints using token-based authentication.
- **OpenAPI Documentation**: Interactive API docs auto-generated at `/docs`.
- **Structured Validation**: Strict validation of payloads, headers, trailers, and body records as per OpenAPI specification.
- **Error Handling**: Returns structured error responses for validation and processing failures.
- **Pagination**: GET endpoint supports pagination for listing records.

## Setup Instructions

1. Clone the repository:

   ```
   git clone https://github.com/Alamnzr123/OpenAPI-data-retrievals
   cd fastapi-project
   ```

2. Create a virtual environment:

   ```
   python -m venv venv
   ```

3. Activate the virtual environment:

   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the root directory and add your environment variables, for example:

   ```
   DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/database_name
   DEBUG=True
   ```

## Usage

To run the FastAPI application, execute:

```
uvicorn app.main:app --reload
```

Access the interactive API documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## API Testing with POSTMAN

### 1. Obtain an Access Token

- **Method:** POST
- **URL:** `http://localhost:8000/token`
- **Body:** `x-www-form-urlencoded`
  - `username`: `administrator`
  - `password`: `abcd1234`

**Response Example:**

```json
{
  "access_token": "administrator_token",
  "token_type": "bearer"
}
```

### 2. Test the POST Endpoint

- **Method:** POST
- **URL:** `http://localhost:8000/interface/001`
- **Headers:**
  - `Authorization: Bearer administrator_token`
  - `Content-Type: text/plain`
- **Body:** (raw, text)

```
1|1200.50|2025-09-26 18:07:02
2|The Silent Forest|Alice Johnson|2023-04-15
2|Echoes of Tomorrow|Michael Chen|2021-09-30
99|2
```

### 3. Test the GET Endpoint

- **Method:** GET
- **URL:** `http://localhost:8000/interface/001?skip=0&limit=10`
- **Headers:**
  - `Authorization: Bearer administrator_token`

### 4. View API Documentation

Visit [http://localhost:8000/docs](http://localhost:8000/docs) for interactive OpenAPI documentation and testing.
