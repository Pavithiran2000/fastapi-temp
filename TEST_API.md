# API Testing Guide

## Test Script: `test_api.py`

A comprehensive Python script to test all API endpoints in your FastAPI application.

## Prerequisites

```powershell
# Install required package
pip install requests

# Or install all dependencies
pip install -r requirements.txt
```

## Running the Tests

### 1. Start the FastAPI Server

```powershell
# In one terminal, start the server
uvicorn main:app --reload
```

### 2. Run the Test Script

```powershell
# In another terminal, run the test script
python test_api.py
```

### 3. Test a Different Server

```powershell
# Test against a different URL
python test_api.py http://localhost:8000
```

## What Gets Tested

The script tests all API endpoints in sequence:

### ✅ Public Endpoints

1. **GET /health** - Health check
2. **GET /** - Root endpoint
3. **GET /tasks** (unauthorized) - Verify authentication required

### ✅ Authentication Flow

4. **POST /auth/signup** - Create new user
5. **POST /auth/login** - Login and get tokens (HTTP-only cookies)
6. **POST /auth/refresh** - Refresh access token
7. **POST /auth/logout** - Logout and clear cookies

### ✅ Task Operations (Protected)

8. **POST /tasks** - Create a new task
9. **GET /tasks** - Get all tasks
10. **PUT /tasks/{id}** - Update a task
11. **DELETE /tasks/{id}** - Delete a task

## Test Output

The script provides color-coded output:

```
═══════════════════════════════════════════════════════════════
        FastAPI Application - Comprehensive API Test Suite
═══════════════════════════════════════════════════════════════

Base URL: http://127.0.0.1:8000
Test User: testuser_123456@example.com

Running 11 tests...

Testing: GET /health... ✓ PASSED
  Response: {'status': 'OK'}

Testing: POST /auth/signup... ✓ PASSED
  User ID: 1
  Email: testuser_123456@example.com
  Name: Test User

Testing: POST /auth/login... ✓ PASSED
  Message: Login successful
  Access Token: ✓ Set in cookies
  Refresh Token: ✓ Set in cookies

Testing: POST /tasks... ✓ PASSED
  Task ID: 1
  Title: Test Task from API Test Script
  Completed: False

[... more tests ...]

═══════════════════════════════════════════════════════════════
                            Test Summary
═══════════════════════════════════════════════════════════════

Total Tests: 11
✓ Passed: 11
✗ Failed: 0
Pass Rate: 100.0%

🎉 All tests passed successfully!
```

## Features

- ✅ **Automatic Test User Creation** - Creates unique test user for each run
- ✅ **Cookie-based Authentication** - Tests HTTP-only cookie handling
- ✅ **Color-coded Output** - Easy to read test results
- ✅ **Detailed Logging** - Shows request/response details
- ✅ **Error Handling** - Graceful error messages
- ✅ **Comprehensive Coverage** - Tests all CRUD operations
- ✅ **Exit Codes** - Returns 0 on success, 1 on failure (CI/CD friendly)

## Test Sequence

The tests run in a specific order to ensure proper flow:

```
1. Check server is running (health check)
2. Test unauthorized access (should fail)
3. Create test user (signup)
4. Login with test user (get cookies)
5. Create a task (authenticated)
6. List all tasks (authenticated)
7. Update the task (authenticated)
8. Refresh access token (authenticated)
9. Delete the task (authenticated)
10. Logout (clear cookies)
```

## Customization

You can modify the test script to:

- Change the test user data
- Add more test cases
- Test different scenarios
- Customize output format

### Example: Custom Test User

```python
# In test_api.py, modify the __init__ method:
self.test_user = {
    "firstname": "John",
    "lastname": "Doe",
    "email": f"john.doe_{self._generate_random()}@example.com",
    "password": "MyCustomPassword123!"
}
```

## Troubleshooting

### Error: "Cannot connect to server"

**Solution:** Make sure the FastAPI server is running:

```powershell
uvicorn main:app --reload
```

### Error: "Import 'requests' could not be resolved"

**Solution:** Install the requests library:

```powershell
pip install requests
```

### Error: "Email already registered"

**Solution:** The script automatically generates unique emails using timestamps. If you still see this error, the database might have stale data from a previous run with the same timestamp. Just run the script again.

### Tests fail with "401 Unauthorized"

**Solution:** Check that:

1. The server is running correctly
2. JWT tokens are being set in cookies
3. The SECRET_KEY in `.env` is configured

## CI/CD Integration

The script is designed to work in CI/CD pipelines:

```yaml
# Example GitHub Actions workflow
- name: Run API Tests
  run: |
    uvicorn main:app &
    sleep 5
    python test_api.py
```

The script exits with:

- **Exit code 0** - All tests passed
- **Exit code 1** - Some tests failed or server not running

## Manual Testing Alternative

If you prefer manual testing, use the Swagger UI:

1. Open http://127.0.0.1:8000/docs
2. Click on any endpoint
3. Click "Try it out"
4. Fill in parameters
5. Click "Execute"

## Additional Test Scripts

### Quick Health Check

```python
# quick_test.py
import requests

response = requests.get("http://127.0.0.1:8000/health")
print(f"Status: {response.json()}")
```

### Test Specific Endpoint

```python
# test_login.py
import requests

response = requests.post(
    "http://127.0.0.1:8000/auth/login",
    json={
        "email": "test@example.com",
        "password": "password123"
    }
)
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")
```

## Need Help?

- Check the main README.md for API documentation
- See QUICKREF.txt for quick command reference
- Open Swagger UI at http://127.0.0.1:8000/docs for interactive testing
