from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone


class UserManager(BaseUserManager):
    """
    Custom user manager for the User model.
    
    This provides methods to create users and superusers.
    Django requires a custom manager when using a custom user model.
    """
    
    def create_user(self, email, name, password=None, **extra_fields):
        """
        Create and return a regular user with an email and password.
        
        Args:
            email (str): User's email address (required, unique identifier)
            name (str): User's full name
            password (str): User's password (will be hashed)
            **extra_fields: Additional fields (like date_joined)
        
        Returns:
            User: The created user instance
        """
        if not email:
            raise ValueError('Email address is required')
        
        # Normalize email (convert to lowercase)
        email = self.normalize_email(email)
        
        # Create user instance
        user = self.model(email=email, name=name, **extra_fields)
        
        # Hash the password (never store plain text passwords!)
        user.set_password(password)
        
        # Set default date_joined if not provided
        if 'date_joined' not in extra_fields:
            user.date_joined = timezone.now()
        
        # Save to database
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, name, password=None, **extra_fields):
        """
        Create and return a superuser (admin).
        
        Superusers have all permissions and can access the admin panel.
        
        Args:
            email (str): Admin's email address
            name (str): Admin's name
            password (str): Admin's password
        
        Returns:
            User: The created superuser instance
        """
        # Set admin-specific flags
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        
        # Validate that required flags are set
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        # Create and return the superuser
        return self.create_user(email, name, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User model for the Mood-Based Music Recommender.
    
    This model extends Django's AbstractBaseUser to provide a custom user model
    with email as the unique identifier instead of username.
    
    Fields:
        email (EmailField): Unique email address - used for authentication
        name (CharField): User's full name
        date_joined (DateTimeField): When the user registered
        is_active (BooleanField): Whether the user account is active
        is_staff (BooleanField): Whether the user can access admin panel
        is_superuser (BooleanField): Whether the user has all permissions
    """
    
    # Core fields
    email = models.EmailField(
        verbose_name='email address',
        max_length=255,
        unique=True,  # Email must be unique
        db_index=True,  # Optimize database lookups by email
    )
    name = models.CharField(
        verbose_name='full name',
        max_length=100,
    )
    date_joined = models.DateTimeField(
        verbose_name='date joined',
        default=timezone.now,
    )
    
    # Admin/Permission flags
    is_active = models.BooleanField(
        verbose_name='active',
        default=True,  # Users are active by default
    )
    is_staff = models.BooleanField(
        verbose_name='staff status',
        default=False,  # Regular users are not staff
    )
    is_superuser = models.BooleanField(
        verbose_name='superuser status',
        default=False,
    )
    
    # Use the custom manager
    objects = UserManager()
    
    # Django uses USERNAME_FIELD to identify which field is the unique identifier
    USERNAME_FIELD = 'email'
    
    # Required fields for creating a superuser (in addition to password)
    REQUIRED_FIELDS = ['name']
    
    class Meta:
        """
        Metadata about the User model.
        
        Attributes:
            verbose_name: Human-readable name for single object
            verbose_name_plural: Human-readable name for multiple objects
            db_table: Database table name
            ordering: Default ordering for query results
        """
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        db_table = 'accounts_user'
        ordering = ['-date_joined']  # Newest users first
    
    def __str__(self):
        """
        Return string representation of the user.
        
        This is what you'll see in the Django admin panel.
        """
        return f"{self.name} <{self.email}>"
    
    def get_full_name(self):
        """
        Return the user's full name.
        
        This method is called by Django in various places.
        """
        return self.name
    
    def get_short_name(self):
        """
        Return the user's short name (just the name).
        """
        return self.name
