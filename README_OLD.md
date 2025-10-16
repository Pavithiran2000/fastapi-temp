# FastAPI Monolithic Application

> A production-ready FastAPI application with JWT authentication, PostgreSQL database, and comprehensive task management features.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-green.svg)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-blue.svg)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Quick Start](#-quick-start)
- [API Documentation](#-api-documentation)
- [Testing](#-testing)
- [Database Migrations](#-database-migrations)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Additional Documentation](#-additional-documentation)

## ✨ Features

### 🔐 Authentication & Security
- User registration with email validation
- JWT-based authentication with access and refresh tokens
- HTTP-only cookies for secure token storage
- Bcrypt password hashing
- CORS middleware configured
- Protected routes with dependency injection

### ✅ Task Management (CRUD)
- Create, Read, Update, Delete tasks
- User-specific task ownership
- Task completion tracking
- Relationship-based data integrity

### 🗄️ Database
- PostgreSQL with SQLAlchemy ORM
- Alembic for version-controlled migrations
- Timezone-aware datetime columns
- Foreign key relationships with cascade delete
- Automatic created_at/updated_at timestamps

### 🧪 Testing
- Comprehensive API test suite (11 tests)
- Automated test script with colored output
- 100% pass rate validation
- Cookie and authentication flow testing

## 🏗️ Architecture

## 🏗️ Architecture

**Monolithic Design** with clean separation of concerns:

```
fastapi-template/
├── main.py                          # Application entry point
├── app/
│   ├── core/
│   │   ├── config.py                # Environment & settings management
│   │   └── security.py              # JWT & password utilities
│   ├── db/
│   │   ├── base.py                  # SQLAlchemy base & common fields
│   │   └── session.py               # Database connection & sessions
│   ├── models/
│   │   ├── user.py                  # User database model
│   │   └── task.py                  # Task database model
│   ├── schemas/
│   │   ├── user_schema.py           # User validation schemas
│   │   └── task_schema.py           # Task validation schemas
│   ├── routes/
│   │   ├── auth.py                  # Authentication endpoints
│   │   └── task.py                  # Task CRUD endpoints
│   └── crud/
│       ├── user_crud.py             # User database operations
│       └── task_crud.py             # Task database operations
├── migrations/                      # ⚠️ COMMIT TO GIT
│   ├── env.py                       # Alembic configuration (EDIT THIS!)
│   ├── script.py.mako               # Migration template
│   └── versions/                    # Version-controlled migrations
├── test_api.py                      # Comprehensive API test suite
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment template
├── .env                             # Your config (NOT in git)
└── alembic.ini                      # Alembic settings
```

**Why Monolithic?**
- Single codebase - easier to develop and debug
- Simplified deployment - one application to deploy
- Shared resources - efficient database connections
- Perfect for small to medium applications
- Can be migrated to microservices later if needed

## 🛠️ Tech Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Framework** | FastAPI | 0.115.0 | High-performance web framework |
| **Server** | Uvicorn | Latest | ASGI server with hot-reload |
| **Database** | PostgreSQL | 13+ | Relational database |
| **ORM** | SQLAlchemy | 2.0.35 | Database abstraction layer |
| **Migrations** | Alembic | 1.13.3 | Version control for database |
| **Authentication** | Python-Jose | Latest | JWT token generation |
| **Password** | Passlib[bcrypt] | Latest | Secure password hashing |
| **Validation** | Pydantic | 2.9.2 | Data validation & settings |
| **DB Driver** | psycopg2-binary | 2.9.9 | PostgreSQL adapter |
| **Testing** | Requests | 2.32.3 | API testing library |

## 🚀 Quick Start

### Prerequisites

- **Python** 3.10+ ([Download](https://www.python.org/downloads/))
- **PostgreSQL** 13+ ([Download](https://www.postgresql.org/download/))
- **Git** (optional) ([Download](https://git-scm.com/))

### Installation (5 minutes)

**1. Clone & Navigate**
```powershell
git clone <repository-url>
cd fastapi-template
```

**2. Create Virtual Environment**
```powershell
# Windows PowerShell
python -m venv venv
.\venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

**3. Install Dependencies**
```powershell
pip install -r requirements.txt
```

**4. Create Database**
```powershell
# Using createdb command
createdb -U postgres mydb

# OR using psql
psql -U postgres
CREATE DATABASE mydb;
\q
```

**5. Configure Environment**
```powershell
# Copy template
Copy-Item .env.example .env

# Edit .env with your details
notepad .env  # Windows
nano .env     # Linux/Mac
```

**.env Configuration:**
```env
# Database Connection
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/mydb

# Security (⚠️ CHANGE IN PRODUCTION!)
SECRET_KEY=your-super-secret-key-min-32-characters-long
ALGORITHM=HS256

# Token Expiration
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS Origins (comma-separated)
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

**6. Initialize Migrations (First Time Only)**

If `migrations/` folder doesn't exist:
```powershell
alembic init migrations
```

Then **edit** `migrations/env.py` (add after imports):
```python
# Import your models
from app.core.config import settings
from app.db.base import Base
from app.models.user import User
from app.models.task import Task

# Set database URL (add after config = context.config)
config.set_main_option('sqlalchemy.url', settings.DATABASE_URL)

# Set metadata (replace target_metadata = None)
target_metadata = Base.metadata
```

**7. Create & Apply Migrations**
```powershell
# Generate migration from models
alembic revision --autogenerate -m "Initial migration"

# Apply to database
alembic upgrade head

# Verify
alembic current
```

**8. Run Application**
```powershell
uvicorn main:app --reload
```

**9. Test It!**
```powershell
# In another terminal
python test_api.py
```

✅ **Success!** You should see:
```
🎉 All tests passed successfully!
Total Tests: 11, ✓ Passed: 11, ✗ Failed: 0, Pass Rate: 100.0%
```

### Access Points

- 📖 **Swagger UI**: http://127.0.0.1:8000/docs
- 📘 **ReDoc**: http://127.0.0.1:8000/redoc  
- 💓 **Health Check**: http://127.0.0.1:8000/health
- 🏠 **Root**: http://127.0.0.1:8000/

## 📚 API Documentation

### Authentication

#### Signup
```http
POST /auth/signup
Content-Type: application/json

{
  "firstname": "John",
  "lastname": "Doe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

#### Login
```http
POST /auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword123"
}
```
Response: Sets `access_token` and `refresh_token` cookies

#### Refresh Token
```http
POST /auth/refresh
```
Requires: `refresh_token` cookie

#### Logout
```http
POST /auth/logout
```
Clears authentication cookies

### Tasks (Requires Authentication)

#### Create Task
```http
POST /tasks
Content-Type: application/json

{
  "title": "Complete project",
  "description": "Finish the FastAPI implementation",
  "completed": false
}
```

#### Get All Tasks
```http
GET /tasks
```

#### Update Task
```http
PUT /tasks/{id}
Content-Type: application/json

{
  "title": "Updated title",
  "completed": true
}
```

#### Delete Task
```http
DELETE /tasks/{id}
```

### Health Check
```http
GET /health
```
Returns: `{"status": "OK"}`

## 🗄️ Database Migrations with Alembic

Alembic is a database migration tool for SQLAlchemy. This project comes with Alembic pre-configured.

### Initial Setup (First Time Only)

The migrations folder is already set up. You just need to create your first migration:

```powershell
# Step 1: Make sure your database is created and .env is configured
# Step 2: Create the initial migration from your models
alembic revision --autogenerate -m "Initial migration - create users and tasks tables"

# Step 3: Review the generated file in migrations/versions/ folder

# Step 4: Apply the migration
alembic upgrade head
```

### Working with Migrations

#### Create a new migration after changing models
```powershell
# After modifying models in app/models/, create a migration
alembic revision --autogenerate -m "Add new column to users table"

# Always review the generated migration file before applying!
```

#### Apply migrations
```powershell
# Apply all pending migrations
alembic upgrade head

# Apply one migration at a time
alembic upgrade +1

# Apply to a specific revision
alembic upgrade <revision_id>
```

#### Rollback migrations
```powershell
# Rollback one migration
alembic downgrade -1

# Rollback to a specific revision
alembic downgrade <revision_id>

# Rollback all migrations
alembic downgrade base
```

#### View migration information
```powershell
# View migration history
alembic history

# View current database version
alembic current

# View detailed history with verbose output
alembic history --verbose
```

### Migration Best Practices

1. **Always review generated migrations** - Alembic's autogenerate is smart but not perfect
2. **Test migrations** - Test both upgrade and downgrade paths
3. **Never edit applied migrations** - Create a new migration instead
4. **Backup database** - Before running migrations in production
5. **Version control** - Commit migration files to git

### Troubleshooting Migrations

**Error: "Can't locate revision identified by..."**
```powershell
# Check current state
alembic current

# Check history
alembic history

# If needed, stamp to a specific version
alembic stamp head
```

**Error: "Target database is not up to date"**
```powershell
# Apply pending migrations
alembic upgrade head
```

**Need to redo a migration?**
```powershell
# Rollback the migration
alembic downgrade -1

# Delete the migration file from migrations/versions/

# Create a new migration
alembic revision --autogenerate -m "New description"

# Apply it
alembic upgrade head
```

## 🔧 Configuration

All configuration is managed through environment variables in `.env`:

- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Secret key for JWT token signing (change in production!)
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Access token lifetime (default: 30)
- `REFRESH_TOKEN_EXPIRE_DAYS`: Refresh token lifetime (default: 7)

## 🧪 Testing

### Automated Testing with Python Script

We provide a comprehensive test script that tests all API endpoints:

```powershell
# Make sure the server is running in one terminal
uvicorn main:app --reload

# In another terminal, run the test script
python test_api.py
```

The test script will:
- ✅ Test all 11 endpoints (health, auth, tasks)
- ✅ Create a unique test user automatically
- ✅ Test JWT authentication with cookies
- ✅ Perform full CRUD operations on tasks
- ✅ Show color-coded results (green=pass, red=fail)
- ✅ Display a summary with pass rate

Example output:
```
══════════════════════════════════════════════════════════
   FastAPI Application - Comprehensive API Test Suite
══════════════════════════════════════════════════════════

Testing: GET /health... ✓ PASSED
Testing: POST /auth/signup... ✓ PASSED
Testing: POST /auth/login... ✓ PASSED
Testing: POST /tasks... ✓ PASSED
Testing: GET /tasks... ✓ PASSED
[... more tests ...]

══════════════════════════════════════════════════════════
                      Test Summary
══════════════════════════════════════════════════════════

Total Tests: 11
✓ Passed: 11
✗ Failed: 0
Pass Rate: 100.0%

🎉 All tests passed successfully!
```

**See `TEST_API.md` for detailed testing guide.**

### Manual Testing

You can test the API manually using:

- **Swagger UI**: http://localhost:8000/docs (Recommended - Interactive)
- **ReDoc**: http://localhost:8000/redoc (Alternative documentation)
- **curl**: Command-line HTTP client
- **Postman**: API testing tool
- **httpx**: Python HTTP client (included in requirements.txt)

Example curl commands:

```bash
# Signup
curl -X POST "http://localhost:8000/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{"firstname":"John","lastname":"Doe","email":"john@example.com","password":"password123"}'

# Login
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"john@example.com","password":"password123"}' \
  -c cookies.txt

# Get tasks (using saved cookies)
curl -X GET "http://localhost:8000/tasks" -b cookies.txt
```

## 📝 Notes

- Tokens are stored in **HTTP-only cookies** for security
- Set `secure=True` in cookie configuration when using HTTPS in production
- Update `SECRET_KEY` to a strong random value in production
- The application uses bcrypt for password hashing
- CORS is configured to allow `http://localhost:3000` by default

## 🛡️ Security Considerations

1. **Change SECRET_KEY**: Generate a strong secret key for production
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```

2. **Use HTTPS**: Enable `secure=True` for cookies in production

3. **Update CORS**: Configure appropriate origins for your frontend

4. **Database Security**: Use strong passwords and restrict database access

5. **Environment Variables**: Never commit `.env` file to version control

## 📄 License

This project is provided as-is for educational and development purposes.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!
