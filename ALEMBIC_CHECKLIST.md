# ✅ Alembic Initialization Checklist

Use this checklist to set up Alembic migrations from scratch.

## Prerequisites

- [ ] Virtual environment activated: `.\venv\Scripts\activate`
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] `.env` file created and configured with DATABASE_URL
- [ ] PostgreSQL database created: `createdb mydb`

## Step 1: Initialize Alembic

```powershell
alembic init migrations
```

- [ ] Command executed successfully
- [ ] `migrations/` folder created
- [ ] `alembic.ini` file created

## Step 2: Configure migrations/env.py

Open `migrations/env.py` and make these changes:

### 2a. Add imports (after line 6)

```python
from app.core.config import settings
from app.db.base import Base
from app.models.user import User
from app.models.task import Task
```

- [ ] Imports added

### 2b. Set database URL (after line 21: `config = context.config`)

```python
config.set_main_option('sqlalchemy.url', settings.DATABASE_URL)
```

- [ ] Database URL configured

### 2c. Set target metadata (replace line ~23: `target_metadata = None`)

```python
target_metadata = Base.metadata
```

- [ ] Target metadata configured

- [ ] File saved

## Step 3: Create Initial Migration

```powershell
alembic revision --autogenerate -m "Initial migration - create users and tasks tables"
```

- [ ] Migration file created in `migrations/versions/`
- [ ] File name noted: `____________________________________`

## Step 4: Review Migration File

- [ ] Opened migration file in `migrations/versions/`
- [ ] Verified `users` table creation
- [ ] Verified `tasks` table creation
- [ ] Verified foreign key relationship
- [ ] Looks correct

## Step 5: Apply Migration

```powershell
alembic upgrade head
```

- [ ] Migration applied successfully
- [ ] No errors in output

## Step 6: Verify

```powershell
alembic current
```

- [ ] Shows current revision
- [ ] Matches the generated migration

```powershell
alembic history
```

- [ ] Shows migration history

## Step 7: Verify in Database (Optional)

Connect to PostgreSQL and check:

```sql
\dt
```

- [ ] `users` table exists
- [ ] `tasks` table exists
- [ ] `alembic_version` table exists

```sql
SELECT * FROM alembic_version;
```

- [ ] Shows current migration version

## Step 8: Run Application

```powershell
uvicorn main:app --reload
```

- [ ] Server starts without errors
- [ ] Access http://localhost:8000/docs
- [ ] Swagger UI loads successfully

## Step 9: Test API (Optional)

Using Swagger UI at http://localhost:8000/docs:

- [ ] POST /auth/signup - Create a test user
- [ ] POST /auth/login - Login with test user
- [ ] POST /tasks - Create a task
- [ ] GET /tasks - Retrieve tasks
- [ ] GET /health - Check health endpoint

## ✅ Setup Complete!

If all checkboxes are marked, your Alembic setup is complete!

## 📚 Next Steps

- Read `MIGRATIONS.md` for migration commands
- Read `README.md` for API documentation
- See `QUICKREF.txt` for quick reference

## 🐛 Troubleshooting

### Issue: "No module named 'app'"

- [ ] Make sure you're in project root: `cd F:\fastapi-template`
- [ ] Virtual environment is activated

### Issue: Migration doesn't detect tables

- [ ] Check imports in `migrations/env.py`
- [ ] Verify `target_metadata = Base.metadata`
- [ ] Check models inherit from `Base`

### Issue: Database connection error

- [ ] Verify `.env` DATABASE_URL is correct
- [ ] Check PostgreSQL is running
- [ ] Verify database exists: `psql -l`

### Issue: "Table already exists"

- [ ] Drop and recreate database: `dropdb mydb && createdb mydb`
- [ ] Then run: `alembic upgrade head`

## 📝 Notes

Date completed: ******\_\_\_******
Database name: ******\_\_\_******
First migration ID: ******\_\_\_******
Any issues encountered: **********************\_\_\_**********************
