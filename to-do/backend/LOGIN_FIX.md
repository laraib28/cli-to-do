# Login Fix - Step by Step Guide

## ⚠️ Issue Found and Fixed

**Problem 1:** Login endpoint was at `/api/auth/login` but frontend expects `/api/login`
**Problem 2:** Cookie configuration needed adjustment for local development

**Both issues are now FIXED! ✅**

---

## 🔧 What Was Changed

### Fix 1: Corrected Login Endpoint Path

**File:** `backend/app/routers/auth.py`

**Before:**
```python
router = APIRouter(prefix="/auth", tags=["authentication"])
# This made endpoints: /api/auth/login, /api/auth/register
```

**After:**
```python
router = APIRouter(tags=["authentication"])
# Now endpoints are: /api/login, /api/register ✅
```

### Fix 2: Improved Cookie Configuration

**File:** `backend/app/routers/auth.py`

**Added:**
```python
response.set_cookie(
    key="access_token",
    value=token,
    httponly=True,
    samesite="lax",
    max_age=86400,
    path="/",  # NEW: Cookie valid for all paths
)
```

---

## 🚀 CRITICAL: Restart Backend

**The changes will NOT work until you restart the backend!**

### Step 1: Stop Backend

```bash
# In the terminal running uvicorn, press:
Ctrl + C
```

### Step 2: Restart Backend

```bash
cd backend

# IMPORTANT: Use 127.0.0.1 (NOT localhost)
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

**Wait for this message:**
```
INFO:     Application startup complete.
```

### Step 3: Verify Backend is Running

```bash
# In a new terminal
curl http://127.0.0.1:8000/health
```

**Expected:**
```json
{"status":"ok"}
```

---

## ✅ Test Login - Method 1: Using curl

### Test 1: Register a User

```bash
curl -X POST http://127.0.0.1:8000/api/register \
  -H "Content-Type: application/json" \
  -H "Origin: http://localhost:3000" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123",
    "name": "Test User"
  }' \
  -v
```

**Look for in output:**
```
< HTTP/1.1 201 Created
< set-cookie: access_token=eyJ...; Path=/; HttpOnly; SameSite=Lax
< access-control-allow-origin: http://localhost:3000
< access-control-allow-credentials: true
```

**If you see these headers: ✅ Registration works!**

### Test 2: Login with User

```bash
curl -X POST http://127.0.0.1:8000/api/login \
  -H "Content-Type: application/json" \
  -H "Origin: http://localhost:3000" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }' \
  -v
```

**Look for:**
```
< HTTP/1.1 200 OK
< set-cookie: access_token=eyJ...; Path=/; HttpOnly; SameSite=Lax
< access-control-allow-origin: http://localhost:3000
< access-control-allow-credentials: true
```

**If you see these headers: ✅ Login works!**

---

## ✅ Test Login - Method 2: From Frontend

### Prerequisites

1. ✅ Backend restarted (MUST DO!)
2. ✅ Frontend running on `http://localhost:3000`
3. ✅ Browser DevTools open (F12)

### Step-by-Step Test

**1. Open Frontend**
```
http://localhost:3000
```

**2. Open Browser DevTools**
```
Press F12
Go to Network tab
Click "Preserve log" checkbox
```

**3. Clear Old Cookies**
```
DevTools → Application → Cookies → http://127.0.0.1:8000
Right-click → Clear (delete all old cookies)
```

**4. Try to Login**
```
Email: test@example.com
Password: testpass123
Click Login button
```

**5. Check Network Tab**

Look for request: `POST http://127.0.0.1:8000/api/login`

**Click on it and check Response Headers:**
```
✅ Status: 200 OK
✅ access-control-allow-origin: http://localhost:3000
✅ access-control-allow-credentials: true
✅ set-cookie: access_token=...; Path=/; HttpOnly; SameSite=Lax
```

**6. Check Cookie Was Set**
```
DevTools → Application → Cookies → http://127.0.0.1:8000
```

**You should see:**
```
Name: access_token
Value: eyJ... (long token)
Path: /
HttpOnly: ✓
SameSite: Lax
```

**7. Verify Login Success**

After login, you should be redirected to dashboard or tasks page.

---

## 🔍 Debugging Checklist

If login still fails, check each item:

### Backend Checks

```bash
# 1. Backend is running
curl http://127.0.0.1:8000/health
# Expected: {"status":"ok"}

# 2. Login endpoint exists at /api/login (NOT /api/auth/login)
curl -X POST http://127.0.0.1:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}' \
  -v | grep "HTTP"
# Expected: HTTP/1.1 200 OK (or 401 if wrong password)

# 3. CORS headers are present
curl -X POST http://127.0.0.1:8000/api/login \
  -H "Origin: http://localhost:3000" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}' \
  -v | grep -i "access-control"
# Expected: access-control-allow-origin: http://localhost:3000

# 4. Cookie is being set
curl -X POST http://127.0.0.1:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}' \
  -v | grep -i "set-cookie"
# Expected: set-cookie: access_token=...
```

### Frontend Checks

**1. Check API URL**

Frontend should call: `http://127.0.0.1:8000/api/login`
NOT: `http://localhost:8000/api/login`

**2. Check credentials in fetch**

```javascript
fetch('http://127.0.0.1:8000/api/login', {
  method: 'POST',
  credentials: 'include',  // ← MUST HAVE THIS
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ email: '...', password: '...' })
})
```

**3. Check Browser Console**

```
F12 → Console
Look for error messages
```

**Common errors and solutions:**

```
❌ "Failed to fetch"
→ Backend not running or wrong URL

❌ "CORS policy: No 'Access-Control-Allow-Origin'"
→ Backend not restarted or CORS_ORIGINS wrong in .env

❌ "401 Unauthorized"
→ Wrong email/password or user doesn't exist

❌ "404 Not Found"
→ Wrong endpoint URL (should be /api/login not /api/auth/login)
```

---

## 🛠️ Common Issues & Solutions

### Issue 1: "404 Not Found" on Login

**Cause:** Frontend calling old endpoint `/api/auth/login`

**Solution:** Backend now uses `/api/login` (fixed)

**Verify:**
```bash
curl -X POST http://127.0.0.1:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}'
```

Should return 200 or 401 (NOT 404)

---

### Issue 2: "401 Invalid credentials"

**Cause:** User doesn't exist or wrong password

**Solution:** Register user first:
```bash
curl -X POST http://127.0.0.1:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123",
    "name": "Test User"
  }'
```

---

### Issue 3: Login succeeds but cookie not visible

**Cause:** Cookie domain mismatch

**Solution:**
1. Clear all cookies in browser
2. Make sure frontend calls `127.0.0.1:8000` (not `localhost:8000`)
3. Restart backend (MUST DO!)

---

### Issue 4: "Failed to fetch" error

**Cause:** CORS or network issue

**Check:**
```bash
# 1. Backend health
curl http://127.0.0.1:8000/health

# 2. CORS origins in .env
cat backend/.env | grep CORS_ORIGINS
# Should show: CORS_ORIGINS=http://localhost:3000

# 3. Backend logs
# Look at terminal running uvicorn
# Should see login request arrive
```

---

### Issue 5: Cookie set but not sent in next request

**Cause:** Missing `credentials: 'include'` in fetch calls

**Solution:** Every fetch call needs:
```javascript
fetch('http://127.0.0.1:8000/api/...', {
  credentials: 'include'  // ← CRITICAL
})
```

---

## 📋 Complete Test Script

Save this as `test_login.sh`:

```bash
#!/bin/bash

echo "================================"
echo "Testing Login Fix"
echo "================================"
echo ""

# Backend URL
API_URL="http://127.0.0.1:8000/api"

# Test 1: Health check
echo "Test 1: Backend Health"
HEALTH=$(curl -s $API_URL/../health)
if [[ $HEALTH == *"ok"* ]]; then
    echo "✅ Backend is running"
else
    echo "❌ Backend not running"
    exit 1
fi
echo ""

# Test 2: Register (might fail if already exists - OK)
echo "Test 2: Register User"
curl -s -X POST $API_URL/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123","name":"Test User"}' \
  > /dev/null 2>&1
echo "User registration attempted (OK if already exists)"
echo ""

# Test 3: Login
echo "Test 3: Login User"
LOGIN_RESPONSE=$(curl -s -X POST $API_URL/login \
  -H "Content-Type: application/json" \
  -H "Origin: http://localhost:3000" \
  -d '{"email":"test@example.com","password":"testpass123"}' \
  -i)

if [[ $LOGIN_RESPONSE == *"200 OK"* ]]; then
    echo "✅ Login succeeded (200 OK)"
else
    echo "❌ Login failed"
    echo "$LOGIN_RESPONSE"
    exit 1
fi

if [[ $LOGIN_RESPONSE == *"set-cookie: access_token"* ]] || [[ $LOGIN_RESPONSE == *"Set-Cookie: access_token"* ]]; then
    echo "✅ Cookie is being set"
else
    echo "❌ Cookie not found in response"
fi

if [[ $LOGIN_RESPONSE == *"access-control-allow-origin"* ]]; then
    echo "✅ CORS headers present"
else
    echo "❌ CORS headers missing"
fi

if [[ $LOGIN_RESPONSE == *"access-control-allow-credentials: true"* ]]; then
    echo "✅ Credentials allowed"
else
    echo "❌ Credentials not allowed"
fi

echo ""
echo "================================"
echo "Test Complete!"
echo "================================"
echo ""
echo "If all tests pass, login should work from frontend."
echo "If any test fails, check backend logs and .env file."
```

**Run it:**
```bash
cd backend
chmod +x test_login.sh
./test_login.sh
```

---

## 🎯 Quick Fix Checklist

**Must do in order:**

- [ ] Stop backend (Ctrl+C)
- [ ] Restart backend: `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`
- [ ] Wait for "Application startup complete"
- [ ] Test health: `curl http://127.0.0.1:8000/health`
- [ ] Clear browser cookies (DevTools → Application → Cookies → Clear)
- [ ] Try login from frontend
- [ ] Check Network tab for `/api/login` request (NOT `/api/auth/login`)
- [ ] Verify Response has `Set-Cookie` header
- [ ] Verify cookie appears in Application → Cookies
- [ ] Verify redirect to dashboard after login

---

## ✅ Expected Behavior After Fix

**1. Login Request:**
```
POST http://127.0.0.1:8000/api/login
Status: 200 OK
```

**2. Response Headers:**
```
access-control-allow-origin: http://localhost:3000
access-control-allow-credentials: true
set-cookie: access_token=eyJ...; Path=/; HttpOnly; SameSite=Lax
```

**3. Cookie Set:**
```
Name: access_token
Domain: 127.0.0.1
Path: /
HttpOnly: Yes
```

**4. Next Request:**
```
GET http://127.0.0.1:8000/api/tasks
Cookie: access_token=eyJ...
Status: 200 OK
```

---

## 🆘 Still Not Working?

If login still fails after following this guide:

**1. Share exact error from browser console**
```
F12 → Console → Copy error message
```

**2. Share Network tab details**
```
F12 → Network → Click on login request → Copy as cURL
```

**3. Check backend logs**
```
Look at terminal running uvicorn
Copy any error messages
```

**4. Verify endpoint**
```bash
# Check login endpoint is /api/login (not /api/auth/login)
curl -X POST http://127.0.0.1:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}'
```

---

## 📚 Summary

**Fixed Issues:**
1. ✅ Changed endpoint from `/api/auth/login` → `/api/login`
2. ✅ Improved cookie configuration for local development
3. ✅ Added `path="/"` to cookie settings

**Must Do:**
1. ✅ Restart backend (CRITICAL!)
2. ✅ Clear browser cookies
3. ✅ Test login

**Login should now work! 🎉**

Try logging in from the frontend at http://localhost:3000
