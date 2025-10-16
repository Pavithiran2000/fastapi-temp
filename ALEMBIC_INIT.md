# Complete Alembic Setup from Scratch

## 📋 Prerequisites

Before you start, make sure:

- ✅ Virtual environment is activated
- ✅ Dependencies are installed (`pip install -r requirements.txt`)
- ✅ `.env` file is configured with DATABASE_URL
- ✅ PostgreSQL database is created

## 🚀 Step-by-Step Alembic Initialization

### Step 1: Initialize Alembic

```powershell
# This creates the migrations folder and alembic.ini file
alembic init migrations
```

**What this creates:**

```
migrations/
├── __init__.py
├── env.py                  # Environment configuration (we'll edit this)
├── script.py.mako          # Template for new migrations
├── versions/               # Empty folder for migration files
└── README
alembic.ini                 # Alembic configuration file
```

### Step 2: Configure `migrations/env.py`

Open `migrations/env.py` and make the following changes:

#### 2a. Add imports at the top (after existing imports, around line 7):

```python
# Add these imports
from app.core.config import settings
from app.db.base import Base
from app.models.user import User
from app.models.task import Task
```

#### 2b. Set database URL from settings (around line 21):

Find this line:

```python
config = context.config
```

Add right after it:

```python
# Set SQLAlchemy URL from settings
config.set_main_option('sqlalchemy.url', settings.DATABASE_URL)
```

#### 2c. Set target metadata (around line 23):

Find this line:

```python
target_metadata = None
```

Replace with:

```python
target_metadata = Base.metadata
```

**Complete example of the modified section:**

```python
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# ADD THESE IMPORTS
from app.core.config import settings
from app.db.base import Base
from app.models.user import User
from app.models.task import Task

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# ADD THIS LINE - Set database URL from settings
config.set_main_option('sqlalchemy.url', settings.DATABASE_URL)

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# CHANGE THIS LINE
target_metadata = Base.metadata
```

### Step 3: Create Initial Migration

```powershell
# Generate migration from your models
alembic revision --autogenerate -m "Initial migration - create users and tasks tables"
```

**Output:**

```
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.autogenerate.compare] Detected added table 'users'
INFO  [alembic.autogenerate.compare] Detected added table 'tasks'
  Generating migrations\versions\abc123_initial_migration_create_users_and_tasks_tables.py ...  done
```

### Step 4: Review Generated Migration

Open the file in `migrations/versions/` and verify it looks correct:

```python
def upgrade() -> None:
    # Should create 'users' table
    op.create_table('users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.Column('firstname', sa.String(length=100), nullable=False),
        sa.Column('lastname', sa.String(length=100), nullable=False),
        sa.Column('email', sa.String(length=255), nullable=False),
        sa.Column('hashed_password', sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_users_email'), 'users', ['email'], unique=True)
    op.create_index(op.f('ix_users_id'), 'users', ['id'], unique=False)

    # Should create 'tasks' table
    op.create_table('tasks',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.Column('title', sa.String(length=200), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('completed', sa.Boolean(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
```

### Step 5: Apply Migration

```powershell
# Apply the migration to your database
alembic upgrade head
```

**Output:**

```
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade  -> abc123, Initial migration - create users and tasks tables
```

### Step 6: Verify Migration

```powershell
# Check current version
alembic current

# View history
alembic history
```

**Output:**

```
abc123 (head)
```

## ✅ Complete Command Sequence

Here's everything in one place:

```powershell
# 1. Initialize Alembic
alembic init migrations

# 2. Edit migrations/env.py (add imports and configure)
#    - Import settings, Base, User, Task
#    - Set database URL
#    - Set target_metadata

# 3. Create migration
alembic revision --autogenerate -m "Initial migration - create users and tasks tables"

# 4. Review migration file in migrations/versions/

# 5. Apply migration
alembic upgrade head

# 6. Verify
alembic current
alembic history
```

## 🔍 Verify in Database

Connect to your PostgreSQL database and check:

```sql
-- Check tables were created
\dt

-- Should show:
-- users
-- tasks
-- alembic_version

-- Check alembic version
SELECT * FROM alembic_version;
```

## 🎯 Full Example Session

```powershell
PS F:\fastapi-template> .\venv\Scripts\activate
(venv) PS F:\fastapi-template> alembic init migrations

  Creating directory migrations ...  done
  Creating directory migrations\versions ...  done
  Generating alembic.ini ...  done
  Generating migrations\env.py ...  done
  Generating migrations\README ...  done
  Generating migrations\script.py.mako ...  done
  Please edit configuration/connection/logging settings in 'alembic.ini' before proceeding.

(venv) PS F:\fastapi-template> # Now edit migrations/env.py as described above

(venv) PS F:\fastapi-template> alembic revision --autogenerate -m "Initial migration"

INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.autogenerate.compare] Detected added table 'users'
INFO  [alembic.autogenerate.compare] Detected added table 'tasks'
  Generating migrations\versions\abc123_initial_migration.py ...  done

(venv) PS F:\fastapi-template> alembic upgrade head

INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade  -> abc123, Initial migration

(venv) PS F:\fastapi-template> alembic current

abc123 (head)

(venv) PS F:\fastapi-template> uvicorn main:app --reload

INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

## 🐛 Troubleshooting

### Error: "No module named 'app'"

**Solution:** Make sure you're running from the project root directory where `app/` folder exists.

```powershell
cd F:\fastapi-template
.\venv\Scripts\activate
alembic revision --autogenerate -m "Initial"
```

### Error: "Can't locate revision identified by..."

**Solution:** The database might have old migration data. Clear it:

```powershell
# Option 1: Drop the alembic_version table
psql -U postgres mydb -c "DROP TABLE IF EXISTS alembic_version;"
alembic upgrade head

# Option 2: Stamp to current
alembic stamp head
```

### Error: "Target database is not up to date"

**Solution:** Apply pending migrations:

```powershell
alembic upgrade head
```

### No tables detected in autogenerate

**Solution:** Check that:

1. Models are imported in `migrations/env.py`
2. `target_metadata = Base.metadata` is set
3. Models inherit from `Base`

```python
# In migrations/env.py, make sure you have:
from app.models.user import User
from app.models.task import Task
from app.db.base import Base

target_metadata = Base.metadata
```

## 📝 Next Steps

After successful migration:

1. **Run the application:**

   ```powershell
   uvicorn main:app --reload
   ```

2. **Test in browser:**

   - Swagger UI: http://localhost:8000/docs
   - Health check: http://localhost:8000/health

3. **Create a test user:**
   - Use Swagger UI to POST to `/auth/signup`
   - Login with `/auth/login`
   - Create tasks with `/tasks`

## 🎓 Additional Resources

- **Alembic Tutorial:** https://alembic.sqlalchemy.org/en/latest/tutorial.html
- **Autogenerate:** https://alembic.sqlalchemy.org/en/latest/autogenerate.html
- **See also:** `MIGRATIONS.md` for detailed migration commands
