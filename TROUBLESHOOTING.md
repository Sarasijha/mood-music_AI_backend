# 🔧 Troubleshooting Guide - Frontend-Backend Connection

## ⚠️ PROBLEM: Frontend Not Connecting to Backend

You mentioned Django is showing text/errors but not connecting to frontend. Let's fix this step by step.

---

## ✅ STEP 1: Verify Both Servers Are Running

### Check Django Backend
**Terminal 1 should show:**
```
Django version 6.0.3, using settings 'backend.settings'
Starting development server at http://127.0.0.1:8000/
```

✅ **If running:** Good!  
❌ **If not running:** Execute:
```powershell
cd c:\music_app\server
python manage.py runserver
```

### Check React Frontend
**Terminal 2 should show:**
```
VITE v8.0.3 ready in XXXms
➜  Local:   http://localhost:5173/  OR  http://localhost:5174/
```

✅ **If running:** Good!  
❌ **If not running:** Execute:
```powershell
cd c:\music_app\mood-music
npm run dev
```

---

## 🔍 STEP 2: Check Which Port Frontend Is Using

Vite might use port 5173 or 5174. Check your terminal output!

### If Frontend is on Port 5174:
Your Django CORS settings need to include port 5174 (already updated!).

### Verify in Browser:
1. Open `http://localhost:5174` (or whatever port your terminal shows)
2. Press F12 to open DevTools
3. Go to Console tab
4. Look for errors

---

## 🐛 STEP 3: Common Errors & Solutions

### Error: "Failed to fetch" or "Network request failed"

**Cause:** Backend not reachable or CORS issue

**Solutions:**
1. ✅ Verify Django server is running (check Terminal 1)
2. ✅ Verify API URL is correct: `http://127.0.0.1:8000/api`
3. ✅ Check CORS settings in `server/backend/settings.py`:
   ```python
   CORS_ALLOWED_ORIGINS = [
       "http://localhost:5173",
       "http://localhost:5174",  # ← Important!
       "http://127.0.0.1:5173",
       "http://127.0.0.1:5174",  # ← Important!
   ]
   ```
4. ✅ Restart Django server after changing settings

### Error: "CORS policy" or "Access-Control-Allow-Origin"

**Cause:** CORS not configured correctly

**Solutions:**
1. ✅ Check `server/backend/settings.py` has CORS configuration
2. ✅ Make sure `corsheaders` is in INSTALLED_APPS
3. ✅ Make sure CorsMiddleware is in MIDDLEWARE
4. ✅ Restart Django server

### Error: "Cannot read property 'isAuthenticated' of null"

**Cause:** AuthContext not wrapping app properly

**Solutions:**
1. ✅ Check `src/App.jsx` has `<AuthProvider>` wrapper
2. ✅ Restart React dev server

### Error: Page shows blank/white screen

**Cause:** JavaScript error preventing render

**Solutions:**
1. ✅ Press F12 → Check Console for errors
2. ✅ Check Network tab for failed requests
3. ✅ Look for red errors in console

---

## 🧪 STEP 4: Test Backend Connection

### Method 1: Use the Test Page
1. Open: `http://localhost:5174/test-backend.html`
2. Watch the automatic tests run
3. Check which tests pass/fail
4. Read error messages for clues

### Method 2: Manual Testing
Open browser and try these URLs:

**Test 1: Django Admin**
```
http://127.0.0.1:8000/admin/
```
✅ Should show Django admin login page

**Test 2: API Signup Endpoint (will fail without data, but should respond)**
```
http://127.0.0.1:8000/api/auth/signup/
```
✅ Should return JSON error (that's OK - means endpoint exists)

---

## 🔎 STEP 5: Browser DevTools Diagnosis

### Open DevTools (F12)

#### Console Tab
Look for these specific errors:

**Good Signs:**
- `✅ Home page loaded! User is logged in.`
- `🔐 Login submit clicked`
- No red errors

**Bad Signs:**
- Red errors about CORS
- "Failed to fetch" messages
- "NetworkError"
- TypeError messages

#### Network Tab
1. Clear all logs (trash icon)
2. Try to login/signup
3. Look for API calls to `127.0.0.1:8000`
4. Check Status column:
   - ✅ Green (200, 201) = Success
   - ❌ Red (400, 401, 500) = Error
   - ⚠️ Yellow = Failed/CORS issue

Click on failed requests → Check Response tab for error details

#### Application Tab
Check Local Storage:
```
http://localhost:5174/
  → accessToken
  → refreshToken
  → user
```

If tokens exist after login = ✅ Working!

---

## 🔧 STEP 6: Quick Fixes

### Fix 1: Restart Everything
Sometimes the simplest solution works:

```powershell
# Stop both servers (Ctrl+C in each terminal)

# Terminal 1 - Start Backend
cd c:\music_app\server
python manage.py runserver

# Terminal 2 - Start Frontend (NEW TERMINAL)
cd c:\music_app\mood-music
npm run dev
```

### Fix 2: Clear Browser Cache
1. Press Ctrl+Shift+Delete
2. Select "Cached images and files"
3. Clear data
4. Refresh page (Ctrl+F5)

### Fix 3: Check File Paths
Make sure these files exist:
- ✅ `c:\music_app\server\manage.py`
- ✅ `c:\music_app\server\backend\settings.py`
- ✅ `c:\music_app\mood-music\src\App.jsx`
- ✅ `c:\music_app\mood-music\src\services\api.js`

---

## 📋 STEP 7: Verification Checklist

Run through this checklist:

### Backend Checks:
- [ ] Django server starts without errors
- [ ] Can access `http://127.0.0.1:8000/admin/`
- [ ] CORS includes port 5174 in settings.py
- [ ] corsheaders in INSTALLED_APPS
- [ ] CorsMiddleware in MIDDLEWARE

### Frontend Checks:
- [ ] React dev server starts without errors
- [ ] Can access `http://localhost:5174/`
- [ ] No red errors in browser console
- [ ] API URL is `http://127.0.0.1:8000/api` in api.js
- [ ] AuthProvider wraps App component

### Connection Checks:
- [ ] Can navigate to signup page
- [ ] Signup form submits without network errors
- [ ] Can navigate to login page
- [ ] Login form submits without network errors
- [ ] After login, tokens appear in localStorage
- [ ] After login, redirects to home page
- [ ] Home page shows user name and email

---

## 🎯 STEP 8: What You Should See

### Expected Flow (When Everything Works):

1. **Open** `http://localhost:5174/`
   - ✅ Landing page loads
   - ✅ No console errors
   - ✅ Can click "Sign Up" button

2. **Signup** (`/signup`)
   - ✅ Form displays correctly
   - ✅ Fill in name, email, password, confirm password
   - ✅ Click "Sign Up →"
   - ✅ Loading state appears briefly
   - ✅ Redirects to login page
   - ✅ Console shows: `✅ Account created successfully!`

3. **Login** (`/login`)
   - ✅ Form displays correctly
   - ✅ Enter email and password
   - ✅ Click "Login →"
   - ✅ Loading state appears briefly
   - ✅ Redirects to home page
   - ✅ Console shows: `✅ Login successful!`
   - ✅ Console shows: `✅ User authenticated: Your Name`

4. **Home** (`/home`)
   - ✅ Shows "Welcome back, Your Name!"
   - ✅ Shows your email address
   - ✅ Logout button visible
   - ✅ Mood grid displays correctly

5. **Logout**
   - ✅ Click "Logout" button
   - ✅ Redirects to login page
   - ✅ Tokens cleared from localStorage
   - ✅ Console shows: `👋 User logged out`

---

## 💡 STEP 9: Still Having Issues?

### Collect This Information:

1. **What does Terminal 1 (Backend) show?**
   - Copy any error messages

2. **What does Terminal 2 (Frontend) show?**
   - Copy any error messages

3. **What's in browser console? (F12 → Console)**
   - Screenshot or copy red errors

4. **What's in browser network tab? (F12 → Network)**
   - Any failed requests?
   - What status codes?

5. **Can you access these URLs directly?**
   - `http://127.0.0.1:8000/admin/` (should show login)
   - `http://localhost:5174/` (your frontend)

### Then:
- Share the error messages
- Include screenshots if possible
- Mention which step fails

---

## 🚨 EMERGENCY: Nuclear Option

If nothing else works, start fresh:

```powershell
# 1. Stop all servers

# 2. Clear Node modules (if needed)
cd c:\music_app\mood-music
Remove-Item -Recurse -Force node_modules
Remove-Item package-lock.json
npm install

# 3. Clear Django migrations (development only!)
cd c:\music_app\server
Remove-Item db.sqlite3
python manage.py migrate

# 4. Start backend
python manage.py runserver

# 5. In new terminal, start frontend
cd c:\music_app\mood-music
npm run dev

# 6. Clear browser cache completely
# 7. Try again
```

---

## 📞 Quick Reference

| Component | URL | Command |
|-----------|-----|---------|
| **Backend** | `http://127.0.0.1:8000` | `cd c:\music_app\server && python manage.py runserver` |
| **Frontend** | `http://localhost:5174` | `cd c:\music_app\mood-music && npm run dev` |
| **Admin Panel** | `http://127.0.0.1:8000/admin/` | - |
| **Test Page** | `http://localhost:5174/test-backend.html` | - |

---

## ✨ Success Indicators

You'll know everything is working when:

✅ Both terminals show "ready" messages  
✅ No red errors in browser console  
✅ Can signup with new account  
✅ Can login with credentials  
✅ Home page shows your name  
✅ Home page shows your email  
✅ Logout works correctly  

---

**Still stuck?** Run the test page at `http://localhost:5174/test-backend.html` and share the results!
