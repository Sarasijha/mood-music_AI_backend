from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for the User model.
    
    This serializer is used to convert User model instances to/from JSON.
    It's commonly used in API responses to return user information.
    
    Fields:
        - id: Auto-generated primary key
        - email: User's email address
        - name: User's full name
        - date_joined: When the user registered (read-only)
    """
    
    class Meta:
        model = User
        # Fields that should be included in the serialization
        fields = ['id', 'email', 'name', 'date_joined']
        # Make date_joined read-only (can't be modified through API)
        read_only_fields = ['date_joined']


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for user registration (signup).
    
    This handles the signup process where a new user creates an account.
    It validates the input data and creates a new User instance.
    
    Required fields:
        - name: User's full name
        - email: Unique email address
        - password: Password (will be hashed before saving)
    """
    
    # Add a confirm_password field to ensure passwords match
    confirm_password = serializers.CharField(
        write_only=True,  # Never include in responses, only accept in requests
        required=True,
        style={'input_type': 'password'}  # Hide password in forms
    )
    
    class Meta:
        model = User
        # Fields that can be provided during registration
        fields = ['name', 'email', 'password', 'confirm_password']
        # Ensure password is write-only (never returned in responses)
        extra_kwargs = {
            'password': {
                'write_only': True,
                'style': {'input_type': 'password'},
                'min_length': 8,  # Minimum password length
            },
            'email': {
                'required': True,
            },
            'name': {
                'required': True,
                'min_length': 2,
            }
        }
    
    def validate_email(self, value):
        """
        Validate that the email is not already in use.
        
        This method is automatically called by DRF when validating the email field.
        The naming convention is: validate_<field_name>
        
        Args:
            value: The email address provided by the user
        
        Returns:
            str: The validated email address
        
        Raises:
            serializers.ValidationError: If email already exists
        """
        # Check if a user with this email already exists
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                'A user with this email address already exists.'
            )
        return value
    
    def validate(self, data):
        """
        Validate that both password fields match.
        
        This method validates multiple fields together.
        It's called after individual field validators.
        
        Args:
            data: Dictionary containing all validated field data
        
        Returns:
            dict: The validated data
        
        Raises:
            serializers.ValidationError: If passwords don't match
        """
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': 'Passwords do not match.'
            })
        
        # Remove confirm_password from data since it's not needed
        # We only used it for validation
        data.pop('confirm_password')
        
        return data
    
    def create(self, validated_data):
        """
        Create and return a new user instance.
        
        This method is called when saving the serializer.
        It uses our custom UserManager to properly hash the password.
        
        Args:
            validated_data: Dictionary of validated field data
        
        Returns:
            User: The newly created user instance
        """
        # Use the custom user manager to create the user
        # This ensures the password is properly hashed
        user = User.objects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            password=validated_data['password']
        )
        return user


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Custom serializer for JWT token authentication (login).
    
    This extends the default SimpleJWT serializer to include
    additional user information in the login response.
    
    When a user logs in successfully, the response includes:
        - access: JWT access token (for authenticated requests)
        - refresh: JWT refresh token (to get new access tokens)
        - user: Basic user information (id, email, name)
    
    This is useful so the frontend doesn't need to make a separate
    API call to get user info after login.
    """
    
    def validate(self, attrs):
        """
        Validate login credentials and add user data to response.
        
        This method:
        1. Calls the parent validate to check credentials and generate tokens
        2. Adds user information to the response
        
        Args:
            attrs: Dictionary containing email and password
        
        Returns:
            dict: Tokens and user information
        
        Raises:
            serializers.ValidationError: If credentials are invalid
        """
        # Call parent method to validate credentials and get tokens
        data = super().validate(attrs)
        
        # Add user information to the response
        # self.user is set by the parent class after successful authentication
        data['user'] = {
            'id': self.user.id,
            'email': self.user.email,
            'name': self.user.name,
        }
        
        return data
