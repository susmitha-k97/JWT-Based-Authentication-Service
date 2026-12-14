# JWT-Based Authentication Service with Hashed Passwords

A beginner-friendly cybersecurity/backend project built with **FastAPI, JWT, Argon2, SQLAlchemy, and SQLite**. It demonstrates secure password storage and token-based authentication for protected API endpoints.

## Features

- User registration with input validation
- Argon2 password hashing (plaintext passwords are never stored)
- Login using username or email
- Signed JWT access tokens with expiration
- Protected `/auth/me` endpoint
- Duplicate account protection
- Generic login failure response
- Automated tests using pytest
- Interactive API documentation through Swagger UI

## Architecture

```text
Client
  |
  | POST /auth/register
  v
FastAPI validation --> Argon2 password hashing --> SQLite users table
  |
  | POST /auth/login
  v
Password verification --> JWT creation
  |
  | Authorization: Bearer <token>
  v
JWT signature/expiry validation --> Protected endpoint
```

## Project structure

```text
jwt_authentication_service/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   └── routes/
│       ├── __init__.py
│       └── auth.py
├── tests/
│   ├── conftest.py
│   └── test_auth.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Requirements

- Python 3.10 or newer
- pip
- Git (for GitHub upload)

## Run locally (Windows PowerShell)

1. Clone your repository or extract this project.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Create your environment file:

```powershell
Copy-Item .env.example .env
```

6. Edit `.env` and replace `JWT_SECRET_KEY` with a long random secret. Generate one with:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

7. Start the API:

```powershell
uvicorn app.main:app --reload
```

Open:
- API home: http://127.0.0.1:8000/
- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## API endpoints

| Method | Endpoint | Purpose | Authentication |
|---|---|---|---|
| GET | `/` | API welcome message | No |
| GET | `/health` | Health check | No |
| POST | `/auth/register` | Create account | No |
| POST | `/auth/login` | Verify credentials and issue JWT | No |
| GET | `/auth/me` | Return current user's profile | Yes |

### 1. Register

`POST /auth/register`

JSON body:

```json
{
  "username": "sample_user",
  "email": "sample@example.com",
  "password": "StrongPass123!"
}
```

Expected result: `201 Created`. The response contains public user details, never the password or password hash.

### 2. Login

`POST /auth/login`

This endpoint accepts form data (`application/x-www-form-urlencoded`), as used by FastAPI's OAuth2 password flow.

Fields:
- `username`: account username or email address
- `password`: account password

Expected response:

```json
{
  "access_token": "<signed-jwt>",
  "token_type": "bearer"
}
```

### 3. Access the protected endpoint

`GET /auth/me`

In Swagger UI, click **Authorize** and enter the access token, or send this header:

```text
Authorization: Bearer <your-access-token>
```

A missing, invalid, or expired token is rejected with HTTP `401`.

## Run tests

```powershell
pytest -v
```

The test suite checks registration, duplicate registration, successful login, wrong-password rejection, and protected-route access control.

## Security design

- **Argon2:** Passwords are stored as one-way password hashes. The original password is not recoverable from the stored hash through normal verification.
- **JWT signature:** The server signs tokens and verifies their signature before trusting their claims.
- **Expiration:** Access tokens expire after the configured number of minutes.
- **Bearer authentication:** Protected endpoints require a valid access token.
- **Input validation:** Pydantic validates usernames, email addresses, and password length.
- **No password disclosure:** Public user responses exclude password hashes.

## Important production considerations

This is an educational baseline, not a complete production identity platform. Before deployment:
- Use HTTPS everywhere.
- Store the JWT secret in a secrets manager or secure environment configuration; never commit `.env`.
- Use a managed database and database migrations (for example, Alembic).
- Add login rate limiting, account lockout/abuse monitoring, and audit logging.
- Add email verification and a secure password-reset flow.
- Consider refresh-token rotation and revocation if long-lived sessions are required.
- Review token storage and CSRF protections based on the client architecture.
- Keep dependencies updated and run security tests.

The default secret in `.env.example` is a placeholder and must be replaced.

## Learning outcomes

By completing this project, you can demonstrate:
1. REST API development using FastAPI.
2. Password hashing and verification using Argon2.
3. JWT creation, signature verification, and expiration.
4. Database operations using SQLAlchemy.
5. Authentication versus authorization.
6. API testing with pytest.

## Future enhancements

- Role-based access control (Admin/User)
- Refresh tokens and token revocation
- Password reset using email OTP
- Login attempt tracking
- PostgreSQL deployment
- Docker support
- CI workflow with GitHub Actions

## License

This project is provided for educational and portfolio use. Add a license file if you intend to distribute it under specific terms.
