"""
Comprehensive API Testing Script for FastAPI Application

This script tests all API endpoints including:
- Health check
- User signup
- User login
- Token refresh
- Task CRUD operations
- Logout

Usage:
    python test_api.py
"""

import requests
import json
from typing import Optional, Dict
import sys


class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'


class APITester:
    """Test suite for FastAPI application"""
    
    def __init__(self, base_url: str = "http://127.0.0.1:8000"):
        self.base_url = base_url
        self.session = requests.Session()
        self.access_token: Optional[str] = None
        self.refresh_token: Optional[str] = None
        self.user_id: Optional[int] = None
        self.task_id: Optional[int] = None
        self.test_user = {
            "firstname": "Test",
            "lastname": "User",
            "email": f"testuser_{self._generate_random()}@example.com",
            "password": "TestPassword123!"
        }
        self.passed_tests = 0
        self.failed_tests = 0
        
    def _generate_random(self) -> str:
        """Generate random string for unique email"""
        import time
        return str(int(time.time() * 1000))[-6:]
    
    def print_header(self, text: str):
        """Print formatted header"""
        print(f"\n{Colors.CYAN}{'='*70}{Colors.END}")
        print(f"{Colors.BOLD}{Colors.CYAN}{text:^70}{Colors.END}")
        print(f"{Colors.CYAN}{'='*70}{Colors.END}\n")
    
    def print_test(self, test_name: str):
        """Print test name"""
        print(f"{Colors.YELLOW}Testing:{Colors.END} {test_name}...", end=" ")
    
    def print_success(self, message: str = "PASSED"):
        """Print success message"""
        print(f"{Colors.GREEN}✓ {message}{Colors.END}")
        self.passed_tests += 1
    
    def print_failure(self, message: str = "FAILED"):
        """Print failure message"""
        print(f"{Colors.RED}✗ {message}{Colors.END}")
        self.failed_tests += 1
    
    def print_info(self, key: str, value: any):
        """Print info line"""
        print(f"  {Colors.BLUE}{key}:{Colors.END} {value}")
    
    def print_json(self, data: Dict):
        """Print JSON data"""
        print(f"{Colors.WHITE}{json.dumps(data, indent=2)}{Colors.END}")
    
    def test_health_check(self) -> bool:
        """Test health check endpoint"""
        self.print_test("GET /health")
        try:
            response = self.session.get(f"{self.base_url}/health")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "OK":
                    self.print_success()
                    self.print_info("Response", data)
                    return True
                else:
                    self.print_failure("Unexpected response")
                    return False
            else:
                self.print_failure(f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_root_endpoint(self) -> bool:
        """Test root endpoint"""
        self.print_test("GET /")
        try:
            response = self.session.get(f"{self.base_url}/")
            
            if response.status_code == 200:
                data = response.json()
                self.print_success()
                self.print_info("Message", data.get("message"))
                return True
            else:
                self.print_failure(f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_signup(self) -> bool:
        """Test user signup"""
        self.print_test("POST /auth/signup")
        try:
            response = self.session.post(
                f"{self.base_url}/auth/signup",
                json=self.test_user
            )
            
            if response.status_code == 201:
                data = response.json()
                self.user_id = data.get("id")
                self.print_success()
                self.print_info("User ID", self.user_id)
                self.print_info("Email", data.get("email"))
                self.print_info("Name", f"{data.get('firstname')} {data.get('lastname')}")
                return True
            else:
                self.print_failure(f"Status code: {response.status_code}")
                if response.status_code == 400:
                    print(f"  {Colors.RED}Error: {response.json().get('detail')}{Colors.END}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_login(self) -> bool:
        """Test user login"""
        self.print_test("POST /auth/login")
        try:
            response = self.session.post(
                f"{self.base_url}/auth/login",
                json={
                    "email": self.test_user["email"],
                    "password": self.test_user["password"]
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # Check if cookies are set
                if 'access_token' in self.session.cookies and 'refresh_token' in self.session.cookies:
                    self.access_token = self.session.cookies.get('access_token')
                    self.refresh_token = self.session.cookies.get('refresh_token')
                    self.print_success()
                    self.print_info("Message", data.get("message"))
                    self.print_info("Access Token", "✓ Set in cookies")
                    self.print_info("Refresh Token", "✓ Set in cookies")
                    return True
                else:
                    self.print_failure("Tokens not set in cookies")
                    return False
            else:
                self.print_failure(f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_create_task(self) -> bool:
        """Test creating a task"""
        self.print_test("POST /tasks")
        try:
            task_data = {
                "title": "Test Task from API Test Script",
                "description": "This is a test task created by the automated test script",
                "completed": False
            }
            
            response = self.session.post(
                f"{self.base_url}/tasks",
                json=task_data
            )
            
            if response.status_code == 201:
                data = response.json()
                self.task_id = data.get("id")
                self.print_success()
                self.print_info("Task ID", self.task_id)
                self.print_info("Title", data.get("title"))
                self.print_info("Completed", data.get("completed"))
                return True
            else:
                self.print_failure(f"Status code: {response.status_code}")
                if response.status_code == 401:
                    print(f"  {Colors.RED}Authentication required{Colors.END}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_get_tasks(self) -> bool:
        """Test getting all tasks"""
        self.print_test("GET /tasks")
        try:
            response = self.session.get(f"{self.base_url}/tasks")
            
            if response.status_code == 200:
                data = response.json()
                self.print_success()
                self.print_info("Total Tasks", len(data))
                if data:
                    print(f"  {Colors.BLUE}Sample Task:{Colors.END}")
                    print(f"    - ID: {data[0].get('id')}")
                    print(f"    - Title: {data[0].get('title')}")
                    print(f"    - Completed: {data[0].get('completed')}")
                return True
            else:
                self.print_failure(f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_update_task(self) -> bool:
        """Test updating a task"""
        if not self.task_id:
            print(f"{Colors.YELLOW}⊗ Skipped: No task to update{Colors.END}")
            return True
        
        self.print_test(f"PUT /tasks/{self.task_id}")
        try:
            update_data = {
                "title": "Updated Test Task",
                "completed": True
            }
            
            response = self.session.put(
                f"{self.base_url}/tasks/{self.task_id}",
                json=update_data
            )
            
            if response.status_code == 200:
                data = response.json()
                self.print_success()
                self.print_info("Task ID", data.get("id"))
                self.print_info("New Title", data.get("title"))
                self.print_info("Completed", data.get("completed"))
                return True
            else:
                self.print_failure(f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_refresh_token(self) -> bool:
        """Test refreshing access token"""
        self.print_test("POST /auth/refresh")
        try:
            response = self.session.post(f"{self.base_url}/auth/refresh")
            
            if response.status_code == 200:
                data = response.json()
                # Check if new access token is set
                if 'access_token' in self.session.cookies:
                    self.print_success()
                    self.print_info("Message", data.get("message"))
                    self.print_info("New Access Token", "✓ Set in cookies")
                    return True
                else:
                    self.print_failure("New token not set")
                    return False
            else:
                self.print_failure(f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_delete_task(self) -> bool:
        """Test deleting a task"""
        if not self.task_id:
            print(f"{Colors.YELLOW}⊗ Skipped: No task to delete{Colors.END}")
            return True
        
        self.print_test(f"DELETE /tasks/{self.task_id}")
        try:
            response = self.session.delete(f"{self.base_url}/tasks/{self.task_id}")
            
            if response.status_code == 204:
                self.print_success()
                self.print_info("Result", "Task deleted successfully")
                return True
            else:
                self.print_failure(f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_logout(self) -> bool:
        """Test user logout"""
        self.print_test("POST /auth/logout")
        try:
            response = self.session.post(f"{self.base_url}/auth/logout")
            
            if response.status_code == 200:
                data = response.json()
                self.print_success()
                self.print_info("Message", data.get("message"))
                self.print_info("Cookies", "✓ Cleared")
                return True
            else:
                self.print_failure(f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def test_unauthorized_access(self) -> bool:
        """Test accessing protected route without authentication"""
        self.print_test("GET /tasks (unauthorized)")
        try:
            # Create a new session without cookies
            response = requests.get(f"{self.base_url}/tasks")
            
            if response.status_code == 401:
                self.print_success("Correctly rejected")
                return True
            else:
                self.print_failure(f"Expected 401, got {response.status_code}")
                return False
        except Exception as e:
            self.print_failure(f"Error: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Run all API tests"""
        self.print_header("FastAPI Application - Comprehensive API Test Suite")
        
        print(f"{Colors.BOLD}Base URL:{Colors.END} {self.base_url}")
        print(f"{Colors.BOLD}Test User:{Colors.END} {self.test_user['email']}\n")
        
        # Test sequence
        tests = [
            ("Health Check", self.test_health_check),
            ("Root Endpoint", self.test_root_endpoint),
            ("Unauthorized Access", self.test_unauthorized_access),
            ("User Signup", self.test_signup),
            ("User Login", self.test_login),
            ("Create Task", self.test_create_task),
            ("Get All Tasks", self.test_get_tasks),
            ("Update Task", self.test_update_task),
            ("Refresh Token", self.test_refresh_token),
            ("Delete Task", self.test_delete_task),
            ("User Logout", self.test_logout),
        ]
        
        print(f"{Colors.CYAN}Running {len(tests)} tests...{Colors.END}\n")
        
        for test_name, test_func in tests:
            try:
                test_func()
            except KeyboardInterrupt:
                print(f"\n{Colors.RED}Tests interrupted by user{Colors.END}")
                sys.exit(1)
            except Exception as e:
                print(f"{Colors.RED}Unexpected error in {test_name}: {str(e)}{Colors.END}")
                self.failed_tests += 1
        
        # Print summary
        self.print_summary()
    
    def print_summary(self):
        """Print test summary"""
        total_tests = self.passed_tests + self.failed_tests
        pass_rate = (self.passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        self.print_header("Test Summary")
        
        print(f"{Colors.BOLD}Total Tests:{Colors.END} {total_tests}")
        print(f"{Colors.GREEN}✓ Passed:{Colors.END} {self.passed_tests}")
        print(f"{Colors.RED}✗ Failed:{Colors.END} {self.failed_tests}")
        print(f"{Colors.BOLD}Pass Rate:{Colors.END} {pass_rate:.1f}%\n")
        
        if self.failed_tests == 0:
            print(f"{Colors.GREEN}{Colors.BOLD}🎉 All tests passed successfully!{Colors.END}\n")
            sys.exit(0)
        else:
            print(f"{Colors.RED}{Colors.BOLD}⚠ Some tests failed. Please check the output above.{Colors.END}\n")
            sys.exit(1)


def main():
    """Main function"""
    # Check if server is specified
    base_url = "http://127.0.0.1:8000"
    
    if len(sys.argv) > 1:
        base_url = sys.argv[1]
    
    print(f"\n{Colors.BOLD}Starting API Tests...{Colors.END}")
    print(f"{Colors.BLUE}Make sure the server is running at {base_url}{Colors.END}\n")
    
    # Check if server is running
    try:
        response = requests.get(f"{base_url}/health", timeout=2)
        if response.status_code != 200:
            print(f"{Colors.RED}Error: Server is not responding correctly{Colors.END}")
            sys.exit(1)
    except requests.exceptions.RequestException:
        print(f"{Colors.RED}Error: Cannot connect to server at {base_url}{Colors.END}")
        print(f"{Colors.YELLOW}Please start the server with: uvicorn main:app --reload{Colors.END}\n")
        sys.exit(1)
    
    # Run tests
    tester = APITester(base_url)
    tester.run_all_tests()


if __name__ == "__main__":
    main()
