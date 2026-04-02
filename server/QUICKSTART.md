# 🚀 Quick Start Guide - Django Backend

## ✅ What's Been Created

A complete Django REST API backend with JWT authentication for your Mood-Based Music Recommender app.

### Project Location
```
c:\music_app\server\
```

### Features Implemented
- ✅ User Signup (POST /api/auth/signup/)
- ✅ User Login with JWT tokens (POST /api/auth/login/)
- ✅ User Profile endpoint (GET /api/auth/profile/)
- ✅ Custom User model with email authentication
- ✅ CORS configured for frontend (localhost:5173)
- ✅ Complete documentation with beginner-friendly comments

## 🎯 Running the Backend

### 1. Navigate to Server Directory
```powershell
cd c:\music_app\server
```

### 2. Activate Virtual Environment (if using one)
```powershell
# If you created a virtual environment
venv\Scripts\activate
```

### 3. Run Migrations (First Time Only)
```powershell
python manage.py migrate
```

### 4. Start the Development Server
```powershell
python manage.py runserver
```

The API will be running at: **http://localhost:8000**

## 🧪 Testing the API

### Option 1: PowerShell Test Script (Recommended)
```powershell
cd c:\music_app\server
.\test_api.ps1
```

This runs automated tests for all endpoints!

### Option 2: Manual Testing with PowerShell

**Signup:**
```powershell
$body = @{
    name = "John Doe"
    email = "john@example.com"
    password = "password123"
    confirm_password = "password123"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/auth/signup/" `
    -Method POST -Body $body -ContentType 'application/json'
```

**Login:**
```powershell
$body = @{
    email = "john@example.com"
    password = "password123"
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri "http://localhost:8000/api/auth/login/" `
    -Method POST -Body $body -ContentType 'application/json'

$token = ($response.Content | ConvertFrom-Json).access
```

**Get Profile:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/api/auth/profile/" `
    -Method GET `
    -Headers @{Authorization="Bearer $token"}
```

### Option 3: Web Browser

Visit the admin panel: **http://localhost:8000/admin/**

(Requires creating a superuser first)

## 📡 API Endpoints Summary

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/signup/` | Create new account | ❌ No |
| POST | `/api/auth/login/` | Login & get JWT tokens | ❌ No |
| GET | `/api/auth/profile/` | Get current user info | ✅ Yes |

## 🔑 Example Request/Response

### Signup Request
```json
POST /api/auth/signup/
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepass123",
  "confirm_password": "securepass123"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "email": "john@example.com",
  "name": "John Doe",
  "date_joined": "2024-01-01T12:00:00Z"
}
```

### Login Request
```json
POST /api/auth/login/
{
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Response (200 OK):**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "email": "john@example.com",
    "name": "John Doe"
  }
}
```

## 🛠️ Common Commands

### Create Superuser (Admin Access)
```powershell
python manage.py createsuperuser
```

### Make Migrations (After Model Changes)
```powershell
python manage.py makemigrations
```

### Apply Migrations
```powershell
python manage.py migrate
```

### Check for Issues
```powershell
python manage.py check
```

### Run on Different Port
```powershell
python manage.py runserver 8080
```

## 📁 Project Structure

```
server/
├── backend/              # Django settings
│   ├── settings.py      # Configuration (CORS, JWT, etc.)
│   ├── urls.py          # Main URL routing
│   └── ...
├── accounts/             # Authentication app
│   ├── models.py        # Custom User model
│   ├── serializers.py   # Data serializers
│   ├── views.py         # API endpoints
│   ├── urls.py          # Account URLs
│   └── ...
├── manage.py            # Django CLI tool
├── requirements.txt     # Dependencies
├── test_api.ps1         # PowerShell test script
└── README.md            # Full documentation
```

## 🔧 Frontend Integration

Your React/Vue frontend can now connect to this backend:

```javascript
// Example: Login from React
const login = async (email, password) => {
  const response = await fetch('http://localhost:8000/api/auth/login/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password })
  });
  
  const data = await response.json();
  
  // Store tokens
  localStorage.setItem('accessToken', data.access);
  localStorage.setItem('refreshToken', data.refresh);
  localStorage.setItem('user', JSON.stringify(data.user));
  
  return data;
};

// Example: Protected Request
const getProfile = async () => {
  const token = localStorage.getItem('accessToken');
  
  const response = await fetch('http://localhost:8000/api/auth/profile/', {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    }
  });
  
  return await response.json();
};
```

## ⚙️ Configuration

### Change CORS Settings
Edit `backend/settings.py`:
```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",  # Your frontend port
    "http://127.0.0.1:5173",
]
```

### Change JWT Token Expiration
Edit `backend/settings.py`:
```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),  # 1 hour
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),     # 1 day
}
```

## 🐛 Troubleshooting

### CORS Errors
- Ensure frontend URL is in `CORS_ALLOWED_ORIGINS`
- Restart the Django server after changing settings

### Migration Issues
```powershell
# Reset database (development only!)
Remove-Item db.sqlite3
python manage.py migrate
```

### Port Already in Use
```powershell
# Run on different port
python manage.py runserver 8080
```

### Can't Connect to Server
1. Make sure server is running: `python manage.py runserver`
2. Check firewall settings
3. Try `http://127.0.0.1:8000` instead of `localhost`

## 📚 Next Steps

1. ✅ Backend is ready and tested
2. Connect your React frontend
3. Implement additional features (music recommendations, mood tracking, etc.)
4. Deploy to production when ready

## 📖 Full Documentation

See `README.md` in the server directory for complete documentation.

---

**Need Help?** All files have detailed comments explaining the code.

**Happy Coding! 🎵**
