from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model

from .serializers import (
    UserSerializer,
    UserRegistrationSerializer,
    CustomTokenObtainPairSerializer,
)


User = get_user_model()


class SignupView(generics.CreateAPIView):
    """
    API View for user registration (signup).
    
    Endpoint: POST /api/auth/signup/
    
    This view handles the creation of new user accounts.
    It validates the registration data and creates a new user.
    
    Request Body (JSON):
        {
            "name": "John Doe",           # Required, min 2 characters
            "email": "john@example.com",  # Required, must be unique
            "password": "securepass123",  # Required, min 8 characters
            "confirm_password": "securepass123"  # Required, must match password
        }
    
    Success Response (201 Created):
        {
            "id": 1,
            "email": "john@example.com",
            "name": "John Doe",
            "date_joined": "2024-01-01T12:00:00Z"
        }
    
    Error Responses:
        - 400 Bad Request: Invalid data (email exists, passwords don't match, etc.)
    """
    
    # Use the registration serializer
    serializer_class = UserRegistrationSerializer
    
    # Allow anyone to access this endpoint (no authentication required)
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        """
        Override the create method to customize the response.
        
        This method is called when a POST request is made to signup.
        """
        serializer = self.get_serializer(data=request.data)
        
        # Validate the data
        serializer.is_valid(raise_exception=True)
        
        # Save the user (this calls the create method in the serializer)
        user = serializer.save()
        
        # Return a success response with the user data
        headers = self.get_success_headers(serializer.data)
        return Response(
            UserSerializer(user).data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )


class LoginView(TokenObtainPairView):
    """
    API View for user login (JWT token authentication).
    
    Endpoint: POST /api/auth/login/
    
    This view extends SimpleJWT's TokenObtainPairView to provide
    custom login functionality with additional user data in the response.
    
    Request Body (JSON):
        {
            "email": "john@example.com",
            "password": "securepass123"
        }
    
    Success Response (200 OK):
        {
            "access": "eyJ0eXAiOiJKV1QiLCJhbGci...",  # JWT access token
            "refresh": "eyJ0eXAiOiJKV1QiLCJhbGci...",  # JWT refresh token
            "user": {
                "id": 1,
                "email": "john@example.com",
                "name": "John Doe"
            }
        }
    
    Error Responses:
        - 401 Unauthorized: Invalid credentials
        - 400 Bad Request: Missing email or password
    
    Notes:
        - Access tokens expire after 1 hour (configurable in settings)
        - Refresh tokens can be used to get new access tokens
        - Refresh tokens expire after 1 day (configurable in settings)
    """
    
    # Use our custom serializer that includes user data
    serializer_class = CustomTokenObtainPairSerializer
    
    # Allow anyone to access this endpoint (no authentication required)
    permission_classes = [AllowAny]


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_profile(request):
    """
    API View to get the current authenticated user's profile.
    
    Endpoint: GET /api/auth/profile/
    
    This endpoint returns the profile information of the currently
    authenticated user. Requires a valid JWT access token.
    
    Request Headers:
        Authorization: Bearer <access_token>
    
    Success Response (200 OK):
        {
            "id": 1,
            "email": "john@example.com",
            "name": "John Doe",
            "date_joined": "2024-01-01T12:00:00Z"
        }
    
    Error Responses:
        - 401 Unauthorized: Missing or invalid access token
        - 403 Forbidden: Token expired or not authenticated
    
    How to use:
        1. User logs in and receives access token
        2. Frontend stores the access token
        3. Include token in Authorization header for subsequent requests
        4. This endpoint returns the current user's information
    """
    # request.user is automatically populated by JWT authentication
    # The @permission_classes([IsAuthenticated]) ensures only authenticated users can access
    serializer = UserSerializer(request.user)
    return Response(serializer.data)
