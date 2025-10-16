# FastAPI Project - Quick Setup Commands

## 1️⃣ Initial Setup (First Time)

```powershell
# Navigate to project directory
cd F:\fastapi-template

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
Copy-Item .env.example .env

# Edit .env file with your database credentials
notepad .env
```

## 3️⃣ Initialize Alembic and Create Database

```powershell
# Create PostgreSQL database (run in psql or pgAdmin)
CREATE DATABASE mydb;

# OR use command line
createdb -U postgres mydb

# Initialize Alembic (creates migrations folder and alembic.ini)
alembic init migrations
```

**Important: Configure migrations/env.py**

Open `migrations/env.py` and add these lines:

```python
# Add after other imports (around line 7)
from app.core.config import settings
from app.db.base import Base
from app.models.user import User
from app.models.task import Task

# Add after "config = context.config" (around line 21)
config.set_main_option('sqlalchemy.url', settings.DATABASE_URL)

# Replace "target_metadata = None" with (around line 23)
target_metadata = Base.metadata
```

**See `ALEMBIC_INIT.md` for detailed step-by-step instructions**

## 4️⃣ Create and Apply Migrations

```powershell
# Create initial migration from your models
alembic revision --autogenerate -m "Initial migration - create users and tasks tables"

# Review the generated file in migrations/versions/

# Apply the migration
alembic upgrade head

# Verify migration was applied
alembic current
```

````powershell
# Start FastAPI server
uvicorn main:app --reload

# Or use python directly
python main.py
## 5️⃣ Run the Application

```powershell
# Start FastAPI server
uvicorn main:app --reload

# Or use python directly
python main.py
````

## 6️⃣ Access the Application

- **API Docs (Swagger):** http://localhost:8000/docs
- **Alternative Docs (ReDoc):** http://localhost:8000/redoc
- **Health Check:** http://localhost:8000/health
- **Root:** http://localhost:8000/

## 🔄 Daily Development Workflow

```powershell
# 1. Activate virtual environment
.\venv\Scripts\activate

# 2. Pull latest changes (if using git)
git pull

# 3. Apply any new migrations
alembic upgrade head

# 4. Run the application
uvicorn main:app --reload
```

## 📝 When You Change Models

```powershell
# 1. Modify models in app/models/

# 2. Create migration
alembic revision --autogenerate -m "Description of your changes"

# 3. Review generated file in migrations/versions/

# 4. Apply migration
alembic upgrade head

# 5. Restart the application
```

## 🛠️ Useful Commands

```powershell
# Check current migration version
alembic current

# View migration history
alembic history

# Rollback one migration
alembic downgrade -1

# Rollback all migrations
alembic downgrade base

# Check if dependencies are installed
pip list

# Update dependencies
pip install -r requirements.txt --upgrade
```

## 🧪 Test the API

### Using curl (PowerShell)

```powershell
# Health check
curl http://localhost:8000/health

# Signup
curl -X POST "http://localhost:8000/auth/signup" `
  -H "Content-Type: application/json" `
  -d '{\"firstname\":\"John\",\"lastname\":\"Doe\",\"email\":\"john@example.com\",\"password\":\"password123\"}'

# Login
curl -X POST "http://localhost:8000/auth/login" `
  -H "Content-Type: application/json" `
  -d '{\"email\":\"john@example.com\",\"password\":\"password123\"}' `
  -c cookies.txt

# Get tasks (using cookies)
curl -X GET "http://localhost:8000/tasks" -b cookies.txt
```

### Using Swagger UI (Recommended)

1. Go to http://localhost:8000/docs
2. Click on an endpoint
3. Click "Try it out"
4. Fill in the parameters
5. Click "Execute"

## 🎯 First-Time Complete Setup Example

```powershell
# Complete setup from scratch
cd F:\fastapi-template
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env

# Edit .env - update DATABASE_URL
notepad .env

# Create database
createdb -U postgres mydb

# Create and apply migration
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head

# Run application
uvicorn main:app --reload

# Open browser to http://localhost:8000/docs
```

## 🐛 Common Issues

### Issue: "Import errors" when running

**Solution:** Make sure virtual environment is activated

```powershell
.\venv\Scripts\activate
```

### Issue: "Can't connect to database"

**Solution:** Check your .env DATABASE_URL

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/mydb
```

### Issue: "Alembic can't locate revision"

**Solution:** Stamp the database

```powershell
alembic stamp head
```

### Issue: "Table already exists"

**Solution:** Either drop tables or use existing database

```powershell
# Option 1: Drop and recreate database
dropdb mydb
createdb mydb
alembic upgrade head

# Option 2: Stamp to current version
alembic stamp head
```

## 📚 Additional Resources

- **Detailed Migration Guide:** See `MIGRATIONS.md`
- **Complete Documentation:** See `README.md`
- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **Alembic Docs:** https://alembic.sqlalchemy.org/
