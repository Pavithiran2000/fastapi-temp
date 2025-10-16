# Troubleshooting Test Failures

## Common Issues and Solutions

### ❌ Error: "Status code: 500" on signup

**Symptoms:**

```
Testing: POST /auth/signup... ✗ Status code: 500
```

**Possible Causes:**

1. Database connection issue
2. Datetime configuration problem
3. Missing database tables

**Solutions:**

#### 1. Check Database Connection

```powershell
# Verify .env file has correct DATABASE_URL
cat .env

# Test database connection
psql -U postgres -d mydb -c "SELECT 1;"
```

#### 2. Verify Tables Exist

```powershell
# Check if tables are created
psql -U postgres -d mydb -c "\dt"

# Should show: users, tasks, alembic_version
```

#### 3. Check Server Logs

Look at the uvicorn terminal for detailed error messages:

```
ERROR:    Exception in ASGI application
...
```

#### 4. Recreate Database (Last Resort)

```powershell
# Backup first if needed
pg_dump -U postgres mydb > backup.sql

# Drop and recreate
dropdb -U postgres mydb
createdb -U postgres mydb

# Rerun migrations
alembic upgrade head
```

### ❌ Error: "Connection aborted" or "Connection reset"

**Symptoms:**

```
Testing: POST /auth/login... ✗ Error: ('Connection aborted.', ConnectionResetError(...))
```

**Cause:** Server crashed due to previous error

**Solution:**

1. Check server terminal for crash details
2. Fix the root cause (usually from previous test)
3. Restart server: `uvicorn main:app --reload`
4. Run tests again

### ❌ Error: "Status code: 401" (Unauthorized)

**Symptoms:**

```
Testing: POST /tasks... ✗ Status code: 401
  Authentication required
```

**Cause:** Login failed, so no authentication cookies were set

**Solution:**

1. Fix the login issue first (see above)
2. Ensure cookies are being set correctly
3. Check that SECRET_KEY is set in .env

### ❌ Error: "Cannot connect to server"

**Symptoms:**

```
Error: Cannot connect to server at http://127.0.0.1:8000
Please start the server with: uvicorn main:app --reload
```

**Solution:**

```powershell
# Start the server
uvicorn main:app --reload

# Check it's running
curl http://127.0.0.1:8000/health
```

### ❌ Error: "Email already registered"

**Symptoms:**

```
Testing: POST /auth/signup... ✗ Status code: 400
  Error: Email already registered
```

**Cause:** Test user from previous run still exists

**Solution:**
The test script generates unique emails using timestamps, so this should rarely happen. If it does:

```powershell
# Option 1: Wait 1 second and run again
Start-Sleep -Seconds 1
python test_api.py

# Option 2: Clear test users from database
psql -U postgres mydb -c "DELETE FROM users WHERE email LIKE 'testuser_%';"
```

### ❌ Error: "Import 'requests' could not be resolved"

**Symptoms:**

```
ModuleNotFoundError: No module named 'requests'
```

**Solution:**

```powershell
# Install requests
pip install requests

# Or reinstall all dependencies
pip install -r requirements.txt
```

### ❌ Mixed Results (Some Pass, Some Fail)

**Symptoms:**

```
✓ Passed: 4
✗ Failed: 5
Pass Rate: 44.4%
```

**Solution:**

- Failed tests are usually cascading from an earlier failure
- Focus on fixing the FIRST failed test
- Once fixed, subsequent tests should pass

**Common cascade:**

```
Signup fails (500)
  ↓
Login fails (no user exists)
  ↓
All protected routes fail (401 - not authenticated)
```

## Debugging Tips

### 1. Check Server Logs

Always have the uvicorn terminal visible:

```
INFO:     127.0.0.1:52847 - "POST /auth/signup HTTP/1.1" 500 Internal Server Error
ERROR:    Exception in ASGI application
Traceback (most recent call last):
  ...
[Look for the actual error message here]
```

### 2. Test Endpoints Individually

Test problem endpoints directly:

```python
import requests

# Test signup
response = requests.post(
    "http://127.0.0.1:8000/auth/signup",
    json={
        "firstname": "Test",
        "lastname": "User",
        "email": "test@example.com",
        "password": "password123"
    }
)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
```

### 3. Use Swagger UI

Test manually first to isolate the issue:

1. Open http://127.0.0.1:8000/docs
2. Try POST /auth/signup manually
3. Check the response

### 4. Check Database State

```powershell
# Connect to database
psql -U postgres mydb

# Check users table
SELECT * FROM users;

# Check tasks table
SELECT * FROM tasks;

# Check migration version
SELECT * FROM alembic_version;
```

### 5. Verify Environment Variables

```powershell
# Check .env file
cat .env

# Required variables:
# DATABASE_URL=postgresql+psycopg2://postgres:PASSWORD@localhost:5432/mydb
# SECRET_KEY=your-secret-key
# ALGORITHM=HS256
# ACCESS_TOKEN_EXPIRE_MINUTES=30
# REFRESH_TOKEN_EXPIRE_DAYS=7
# CORS_ORIGINS=http://localhost:3000
```

### 6. Check Python Environment

```powershell
# Verify virtual environment is activated
python --version

# Check installed packages
pip list | Select-String -Pattern "fastapi|sqlalchemy|alembic|requests"

# Should show:
# fastapi==0.115.0
# sqlalchemy==2.0.35
# alembic==1.13.3
# requests==2.32.3
```

## Fresh Start (Nuclear Option)

If all else fails, start fresh:

```powershell
# 1. Stop the server (Ctrl+C)

# 2. Backup database
pg_dump -U postgres mydb > backup_$(Get-Date -Format 'yyyyMMdd_HHmmss').sql

# 3. Drop and recreate database
dropdb -U postgres mydb
createdb -U postgres mydb

# 4. Rerun migrations
alembic upgrade head

# 5. Restart server
uvicorn main:app --reload

# 6. Run tests
python test_api.py
```

## Getting Help

If tests still fail:

1. Check server logs for detailed error messages
2. Review the error message in test output
3. Check database connection with `psql`
4. Verify all dependencies are installed
5. Ensure PostgreSQL is running
6. Check .env configuration

## Success Checklist

Before running tests, verify:

- [ ] PostgreSQL is running
- [ ] Database `mydb` exists
- [ ] Virtual environment is activated
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] .env file is configured
- [ ] Migrations applied: `alembic upgrade head`
- [ ] Server is running: `uvicorn main:app --reload`
- [ ] Server responds: `curl http://127.0.0.1:8000/health`
- [ ] No errors in server logs

If all checked, run:

```powershell
python test_api.py
```

Should see:

```
🎉 All tests passed successfully!
```
