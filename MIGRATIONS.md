# Database Migration Guide

## Quick Start - First Time Setup

```powershell
# 1. Ensure PostgreSQL is running and database is created
# 2. Configure .env file with DATABASE_URL
# 3. Activate virtual environment
.\venv\Scripts\activate

# 4. Create initial migration
alembic revision --autogenerate -m "Initial migration - create users and tasks tables"

# 5. Review generated file in migrations/versions/

# 6. Apply migration to database
alembic upgrade head

# 7. Verify
alembic current
```

## Common Commands

### Creating Migrations

```powershell
# Auto-generate migration from model changes
alembic revision --autogenerate -m "Description of changes"

# Create empty migration (for manual SQL)
alembic revision -m "Custom migration"
```

### Applying Migrations

```powershell
# Apply all pending migrations
alembic upgrade head

# Apply one migration
alembic upgrade +1

# Apply to specific revision
alembic upgrade abc123
```

### Rolling Back

```powershell
# Rollback one migration
alembic downgrade -1

# Rollback to specific revision
alembic downgrade abc123

# Rollback everything
alembic downgrade base
```

### Information Commands

```powershell
# Show current version
alembic current

# Show migration history
alembic history

# Show verbose history
alembic history --verbose

# Show pending migrations
alembic history --indicate-current
```

## Migration Workflow

### 1. Modify Models

```python
# Example: Add a new field to User model in app/models/user.py
class User(Base, BaseModel):
    __tablename__ = "users"

    # ... existing fields ...
    phone = Column(String(20), nullable=True)  # New field
```

### 2. Generate Migration

```powershell
alembic revision --autogenerate -m "Add phone field to users"
```

### 3. Review Generated File

Check `migrations/versions/xxxx_add_phone_field_to_users.py`:

```python
def upgrade() -> None:
    op.add_column('users', sa.Column('phone', sa.String(20), nullable=True))

def downgrade() -> None:
    op.drop_column('users', 'phone')
```

### 4. Apply Migration

```powershell
alembic upgrade head
```

### 5. Test Rollback (optional)

```powershell
alembic downgrade -1  # Test rollback
alembic upgrade head   # Re-apply
```

## Troubleshooting

### Error: "Can't locate revision"

```powershell
# Check what Alembic thinks is current
alembic current

# Manually set to a known revision
alembic stamp head  # or specific revision like abc123
```

### Error: "Target database is not up to date"

```powershell
# Just apply pending migrations
alembic upgrade head
```

### Need to Reset Migrations?

```powershell
# 1. Backup your database!
# 2. Drop all tables (or drop/recreate database)
# 3. Delete all files in migrations/versions/
# 4. Create fresh migration
alembic revision --autogenerate -m "Initial migration"
# 5. Apply it
alembic upgrade head
```

### Migration Not Detecting Changes?

1. Check that models are imported in `migrations/env.py`
2. Ensure `Base.metadata` includes all models
3. Try creating manual migration: `alembic revision -m "Manual changes"`

## Best Practices

✅ **DO:**

- Always review auto-generated migrations
- Test migrations in development first
- Commit migration files to version control
- Backup database before production migrations
- Use descriptive migration messages
- Test both upgrade and downgrade

❌ **DON'T:**

- Edit migrations after they've been applied
- Delete migration files (unless you know what you're doing)
- Skip reviewing auto-generated migrations
- Apply untested migrations to production

## File Structure

```
migrations/
├── __init__.py
├── env.py              # Environment configuration (imports models)
├── script.py.mako      # Template for new migrations
└── versions/           # Generated migration files
    └── xxxx_migration_description.py
```

## Example: Complete Migration Cycle

```powershell
# Starting fresh
PS> alembic revision --autogenerate -m "Initial schema"
INFO  [alembic.autogenerate.compare] Detected added table 'users'
INFO  [alembic.autogenerate.compare] Detected added table 'tasks'
Generating migrations\versions\abc123_initial_schema.py ...  done

PS> alembic upgrade head
INFO  [alembic.runtime.migration] Running upgrade  -> abc123, Initial schema

PS> alembic current
abc123 (head)

# Make a change to models...
PS> alembic revision --autogenerate -m "Add user phone number"
Generating migrations\versions\def456_add_user_phone_number.py ...  done

PS> alembic upgrade head
INFO  [alembic.runtime.migration] Running upgrade abc123 -> def456, Add user phone number

PS> alembic current
def456 (head)

# View history
PS> alembic history
abc123 -> def456 (head), Add user phone number
<base> -> abc123, Initial schema
```

## Production Deployment

```powershell
# 1. Pull latest code with new migrations
git pull origin main

# 2. Activate environment
.\venv\Scripts\activate

# 3. Check current version
alembic current

# 4. See what will be applied
alembic history

# 5. Backup database (important!)
pg_dump -U postgres mydb > backup_$(date +%Y%m%d).sql

# 6. Apply migrations
alembic upgrade head

# 7. Verify
alembic current

# 8. Test application
# 9. If issues, rollback:
#    alembic downgrade -1
```
