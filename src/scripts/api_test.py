#!/usr/bin/env python3
"""Comprehensive API test script for Icelandic Driving Theory Test backend."""

import json
import subprocess
import sys

BASE_URL = "http://localhost:8000/api/v1"

def curl(method, endpoint, data=None, token=None, params=None):
    """Execute curl command and return parsed JSON."""
    cmd = ["curl", "-s", "-X", method]
    
    url = f"{BASE_URL}{endpoint}"
    if params:
        param_str = "&".join(f"{k}={v}" for k, v in params.items())
        url = f"{url}?{param_str}"
    
    cmd.append(url)
    cmd.extend(["-H", "Content-Type: application/json"])
    
    if token:
        cmd.extend(["-H", f"Authorization: Bearer {token}"])
    
    if data:
        cmd.extend(["-d", json.dumps(data)])
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return {"error": f"curl failed: {result.stderr}"}
    
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"error": f"Invalid JSON: {result.stdout[:200]}"}

def test_health():
    """Test health endpoint."""
    result = subprocess.run(["curl", "-s", "http://localhost:8000/health"], capture_output=True, text=True)
    return json.loads(result.stdout)

def test_auth():
    """Test authentication."""
    print("\n=== Authentication Tests ===")
    
    # Login as demo user
    result = curl("POST", "/auth/login", {"email": "demo@example.com", "password": "demo123"})
    if "access_token" not in result:
        print(f"❌ Login failed: {result}")
        return None
    
    token = result["access_token"]
    print("✅ Demo user login successful")
    
    # Get current user
    result = curl("GET", "/auth/me", token=token)
    if "email" in result:
        print(f"✅ Get current user: {result['email']}")
    else:
        print(f"❌ Get current user failed: {result}")
    
    # Login as admin
    result = curl("POST", "/auth/login", {"email": "admin@example.com", "password": "admin123"})
    if "access_token" in result:
        admin_token = result["access_token"]
        print("✅ Admin login successful")
    else:
        admin_token = None
        print(f"❌ Admin login failed: {result}")
    
    return token, admin_token

def test_categories(token):
    """Test categories endpoints."""
    print("\n=== Categories Tests ===")
    
    # List categories
    result = curl("GET", "/categories", token=token)
    if isinstance(result, list):
        print(f"✅ Categories list: {len(result)} categories")
        for cat in result:
            print(f"   - {cat['name']} ({cat['name_icelandic']}): {cat['question_count']} questions")
    else:
        print(f"❌ Categories list failed: {result}")
        return
    
    # Get specific category
    result = curl("GET", "/categories/1", token=token)
    if "id" in result:
        print(f"✅ Get category 1: {result['name']}")
    else:
        print(f"❌ Get category failed: {result}")

def test_questions(token):
    """Test questions endpoints."""
    print("\n=== Questions Tests ===")
    
    # List questions
    result = curl("GET", "/questions", token=token, params={"page_size": 5})
    if "questions" in result:
        print(f"✅ Questions list: {result['total']} total, showing {len(result['questions'])}")
        for q in result["questions"][:3]:
            print(f"   - Q{q['id']}: {q['question'][:60]}... (cat={q['category_id']})")
    else:
        print(f"❌ Questions list failed: {result}")
    
    # Get specific question
    result = curl("GET", "/questions/1", token=token)
    if "id" in result:
        print(f"✅ Get question 1: {result['question'][:60]}...")
    else:
        print(f"❌ Get question failed: {result}")

def test_road_signs(token):
    """Test road signs endpoints."""
    print("\n=== Road Signs Tests ===")
    
    # List road signs
    result = curl("GET", "/road-signs", token=token, params={"page_size": 5})
    if "signs" in result:
        print(f"✅ Road signs list: {result['total']} total, showing {len(result['signs'])}")
        for s in result["signs"][:3]:
            print(f"   - {s['code']}: {s['name_icelandic']} / {s['name_en']}")
    else:
        print(f"❌ Road signs list failed: {result}")
    
    # Get series
    result = curl("GET", "/road-signs/series", token=token)
    if isinstance(result, list):
        print(f"✅ Road sign series: {len(result)} series")
        for s in result:
            print(f"   - {s}")
    else:
        print(f"❌ Road sign series failed: {result}")

def test_test_sessions(token):
    """Test test session endpoints."""
    print("\n=== Test Sessions Tests ===")
    
    # Create test session
    result = curl("POST", "/test-sessions", {"category_id": None, "language": "en"}, token=token)
    if "id" in result:
        session_id = result["id"]
        print(f"✅ Create test session: {session_id}")
    else:
        print(f"❌ Create test session failed: {result}")
        return
    
    # List test sessions
    result = curl("GET", "/test-sessions", token=token)
    if isinstance(result, list):
        print(f"✅ List test sessions: {len(result)} sessions")
    else:
        print(f"❌ List test sessions failed: {result}")
    
    # Get test session
    result = curl("GET", f"/test-sessions/{session_id}", token=token)
    if "id" in result:
        print(f"✅ Get test session: {result['id']}")
    else:
        print(f"❌ Get test session failed: {result}")

def test_attempts(token):
    """Test attempts endpoints."""
    print("\n=== Attempts Tests ===")
    
    # Submit answer
    result = curl("POST", "/attempts", {"question_id": 1, "answer": True, "session_id": None}, token=token)
    if "is_correct" in result:
        print(f"✅ Submit answer: correct={result['is_correct']}, explanation={result['explanation'][:50]}...")
    else:
        print(f"❌ Submit answer failed: {result}")
    
    # Get attempts
    result = curl("GET", "/attempts", token=token, params={"limit": 5})
    if isinstance(result, list):
        print(f"✅ Get attempts: {len(result)} attempts")
    else:
        print(f"❌ Get attempts failed: {result}")

def test_progress(token):
    """Test progress endpoints."""
    print("\n=== Progress Tests ===")
    
    # Overall progress
    result = curl("GET", "/progress", token=token)
    if "total_questions_answered" in result:
        print(f"✅ Overall progress: {result['total_questions_answered']} answered, {result['total_questions_correct']} correct, {result['overall_accuracy']}% accuracy")
    else:
        print(f"❌ Overall progress failed: {result}")
    
    # Category progress
    result = curl("GET", "/progress/category/1", token=token)
    if "category_id" in result:
        print(f"✅ Category 1 progress: {result['questions_answered']} answered, {result['questions_correct']} correct")
    else:
        print(f"❌ Category progress failed: {result}")

def test_admin(admin_token):
    """Test admin endpoints."""
    if not admin_token:
        print("\n=== Admin Tests ===")
        print("⚠️  Skipped (no admin token)")
        return
    
    print("\n=== Admin Tests ===")
    
    # List users
    result = curl("GET", "/admin/users", token=admin_token)
    if isinstance(result, list):
        print(f"✅ List users: {len(result)} users")
        for u in result:
            print(f"   - {u['email']} (admin={u['is_admin']}, active={u['is_active']})")
    else:
        print(f"❌ List users failed: {result}")

def main():
    print("Starting API Tests...")
    
    # Health check
    health = test_health()
    print(f"Health check: {health}")
    
    # Auth
    tokens = test_auth()
    if not tokens:
        print("❌ Authentication failed, stopping tests")
        sys.exit(1)
    
    token, admin_token = tokens
    
    # Run tests
    test_categories(token)
    test_questions(token)
    test_road_signs(token)
    test_test_sessions(token)
    test_attempts(token)
    test_progress(token)
    test_admin(admin_token)
    
    print("\n=== All Tests Completed ===")

if __name__ == "__main__":
    main()