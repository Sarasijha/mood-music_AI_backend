# Mood-Based Music Recommender - Backend API

Django REST API backend for the Mood-Based Music Recommender application.

## 🎯 Features

- ✅ User Authentication (Signup/Login)
- ✅ JWT Token-based Authentication
- ✅ CORS enabled for frontend communication
- ✅ Custom User Model with email authentication
- ✅ Django REST Framework API
- ✅ SimpleJWT for secure token management

## 📁 Project Structure

```
server/
├── backend/              # Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py      # Configuration (CORS, JWT, etc.)
│   ├── urls.py          # Main URL routing
│   └── wsgi.py
├── accounts/             # User authentication app
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py        # Custom User model
│   ├── serializers.py   # DRF serializers
│   ├── urls.py          # Account URL patterns
│   └── views.py         # API views (signup, login, profile)
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
└── .gitignore
```

## 🚀 Setup Instructions

### 1. Create Virtual Environment (Recommended)

```bash
# Navigate to server directory
cd server

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional - for admin access)

```bash
python manage.py createsuperuser
```

Follow the prompts to set email, name, and password.

### 5. Start Development Server

```bash
python manage.py runserver
```

The API will be available at: `http://localhost:8000`

## 📡 API Endpoints

### Authentication Endpoints

#### 1. **User Signup**
```
POST /api/auth/signup/
```

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepass123",
  "confirm_password": "securepass123"
}
```

**Success Response (201 Created):**
```json
{
  "id": 1,
  "email": "john@example.com",
  "name": "John Doe",
  "date_joined": "2024-01-01T12:00:00Z"
}
```

---

#### 2. **User Login**
```
POST /api/auth/login/
```

**Request Body:**
```json
{
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Success Response (200 OK):**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGci...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGci...",
  "user": {
    "id": 1,
    "email": "john@example.com",
    "name": "John Doe"
  }
}
```

**Notes:**
- Access token expires after 1 hour
- Refresh token expires after 1 day
- Use refresh token to get new access tokens

---

#### 3. **Get User Profile** (Requires Authentication)
```
GET /api/auth/profile/
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Success Response (200 OK):**
```json
{
  "id": 1,
  "email": "john@example.com",
  "name": "John Doe",
  "date_joined": "2024-01-01T12:00:00Z"
}
```

---

### Admin Panel

Access the Django admin panel at: `http://localhost:8000/admin/`

(Requires superuser account)

## 🔧 Configuration

### CORS Settings

CORS is configured in `backend/settings.py`:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",  # Vite frontend
    "http://127.0.0.1:5173",
]
```

Add your frontend URL here.

### JWT Settings

Token expiration times can be adjusted in `backend/settings.py`:

```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
}
```

## 🧪 Testing the API

### Using cURL

**Signup:**
```bash
curl -X POST http://localhost:8000/api/auth/signup/ \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Test User\",\"email\":\"test@example.com\",\"password\":\"testpass123\",\"confirm_password\":\"testpass123\"}"
```

**Login:**
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"test@example.com\",\"password\":\"testpass123\"}"
```

**Get Profile:**
```bash
curl -X GET http://localhost:8000/api/auth/profile/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Using Postman/Insomnia

1. Create a new request
2. Set the appropriate endpoint
3. For POST requests, select "JSON" body type
4. Add your JSON data
5. Send the request

## 🗄️ Database

By default, SQLite is used for development:
- Database file: `db.sqlite3`

For production, consider using PostgreSQL or MySQL.

## 🔐 Security Notes

- Never commit `.env` files with real secrets
- Change `SECRET_KEY` in production
- Set `DEBUG = False` in production
- Use HTTPS in production
- Rotate JWT signing keys regularly

## 📝 Additional Commands

### Create a superuser
```bash
python manage.py createsuperuser
```

### Collect static files (for production)
```bash
python manage.py collectstatic
```

### Run with different port
```bash
python manage.py runserver 8080
```

### Check for issues
```bash
python manage.py check
```

## 🤝 Frontend Integration

Your frontend (React/Vue/etc.) should:

1. Store JWT tokens securely (localStorage or httpOnly cookies)
2. Include access token in Authorization header for protected routes:
   ```javascript
   headers: {
     'Authorization': `Bearer ${accessToken}`
   }
   ```
3. Handle token expiration and refresh
4. Implement logout by clearing tokens

## 🐛 Troubleshooting

### CORS Errors
- Ensure frontend URL is in `CORS_ALLOWED_ORIGINS`
- Check that CORS middleware is in MIDDLEWARE list

### Authentication Issues
- Verify JWT tokens are included in headers
- Check token expiration times
- Ensure `AuthenticationMiddleware` is enabled

### Migration Problems
```bash
# Reset migrations (development only!)
rm db.sqlite3
python manage.py migrate
```

## 📚 Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [SimpleJWT Documentation](https://django-rest-framework-simplejwt.readthedocs.io/)
- [CORS Headers](https://github.com/adamchainz/django-cors-headers)

---

**Happy Coding! 🎵**
