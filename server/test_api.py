# Test Script for Mood-Based Music Recommender Backend API
# Run this after starting the server with: python manage.py runserver

import requests
import json

BASE_URL = "http://localhost:8000"

def print_section(title):
    """Print a formatted section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def test_signup():
    """Test user registration"""
    print_section("TEST 1: User Signup")
    
    url = f"{BASE_URL}/api/auth/signup/"
    data = {
        "name": "Test User",
        "email": "testuser@example.com",
        "password": "testpassword123",
        "confirm_password": "testpassword123"
    }
    
    print(f"POST {url}")
    print(f"Data: {json.dumps(data, indent=2)}\n")
    
    response = requests.post(url, json=data)
    
    print(f"Status Code: {response.status_code}")
    
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    except:
        print(f"Response Text: {response.text}\n")
    
    if response.status_code == 201:
        print("✅ Signup successful!")
        return True
    else:
        print("❌ Signup failed!")
        return False

def test_login():
    """Test user login"""
    print_section("TEST 2: User Login")
    
    url = f"{BASE_URL}/api/auth/login/"
    data = {
        "email": "testuser@example.com",
        "password": "testpassword123"
    }
    
    print(f"POST {url}")
    print(f"Data: {json.dumps(data, indent=2)}\n")
    
    response = requests.post(url, json=data)
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"Response: {json.dumps(result, indent=2)}\n")
        print("✅ Login successful!")
        return result.get('access')
    else:
        print(f"Error: {response.json()}\n")
        print("❌ Login failed!")
        return None

def test_profile(access_token):
    """Test getting user profile"""
    print_section("TEST 3: Get User Profile")
    
    if not access_token:
        print("❌ No access token available. Skipping profile test.\n")
        return False
    
    url = f"{BASE_URL}/api/auth/profile/"
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    
    print(f"GET {url}")
    print(f"Headers: Authorization: Bearer {access_token[:20]}...\n")
    
    response = requests.get(url, headers=headers)
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        print("✅ Profile retrieved successfully!")
        return True
    else:
        print(f"Error: {response.json()}\n")
        print("❌ Profile retrieval failed!")
        return False

def test_invalid_login():
    """Test login with invalid credentials"""
    print_section("TEST 4: Invalid Login (Should Fail)")
    
    url = f"{BASE_URL}/api/auth/login/"
    data = {
        "email": "wrong@example.com",
        "password": "wrongpassword"
    }
    
    print(f"POST {url}")
    print(f"Data: {json.dumps(data, indent=2)}\n")
    
    response = requests.post(url, json=data)
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 401:
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        print("✅ Correctly rejected invalid credentials!")
        return True
    else:
        print("❌ Should have rejected invalid credentials!\n")
        return False

def main():
    """Run all API tests"""
    print("\n" + "="*60)
    print("  MOOD-BASED MUSIC RECOMMENDER - API TEST SUITE")
    print("="*60)
    
    try:
        # Test 1: Signup
        signup_success = test_signup()
        
        # Test 2: Login (only if signup succeeded)
        if signup_success:
            access_token = test_login()
            
            # Test 3: Profile (only if login succeeded)
            if access_token:
                test_profile(access_token)
        
        # Test 4: Invalid login (should always fail)
        test_invalid_login()
        
        print_section("TEST SUMMARY")
        print("All tests completed! Check results above.\n")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to server!")
        print("Make sure the Django server is running:")
        print("   python manage.py runserver\n")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}\n")

if __name__ == "__main__":
    main()
