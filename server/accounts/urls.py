"""
URL Configuration for the accounts app.

This module defines all the URL patterns for user authentication endpoints.
These URLs are included in the main project's urls.py under the /api/auth/ prefix.

Endpoints:
    - POST /api/auth/signup/     - User registration
    - POST /api/auth/login/      - User login (get JWT tokens)
    - GET  /api/auth/profile/    - Get current user profile (requires auth)

Example usage in frontend:
    - Signup: fetch('http://localhost:8000/api/auth/signup/', {method: 'POST', ...})
    - Login: fetch('http://localhost:8000/api/auth/login/', {method: 'POST', ...})
    - Profile: fetch('http://localhost:8000/api/auth/profile/', {
        headers: {'Authorization': 'Bearer <access_token>'}
      })
"""

from django.urls import path
from .views import SignupView, LoginView, get_user_profile


# Define the URL patterns for the accounts app (authentication only)
urlpatterns = [
    # Signup endpoint - POST only (create new user)
    # Example: POST /api/auth/signup/
    path(
        'signup/',
        SignupView.as_view(),
        name='signup'
    ),
    
    # Login endpoint - POST only (get JWT tokens)
    # Example: POST /api/auth/login/
    path(
        'login/',
        LoginView.as_view(),
        name='login'
    ),
    
    # Profile endpoint - GET only (get current user info)
    # Requires JWT token in Authorization header
    # Example: GET /api/auth/profile/
    path(
        'profile/',
        get_user_profile,
        name='user-profile'
    ),
]
