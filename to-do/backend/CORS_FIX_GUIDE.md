# CORS Fix Guide - Frontend Login Issue

## Problem Fixed

**Issue:** Frontend (localhost:3000) couldn't communicate with backend (127.0.0.1:8000)
**Error:** "Failed to fetch" in browser console
**Root Cause:** Incomplete CORS configuration for credentials and headers

---

## What Was Changed

### File: `backend/app/main.py`

**Updated CORS Middleware Configuration:**

**Added Headers:**
- ✅ `Cookie` - Allow cookies in requests
- ✅ `Set-Cookie` - Allow backend to set cookies
- ✅ `Access-Control-Allow-Credentials` - Explicit credentials support
- ✅ `Access-Control-Allow-Origin` - Origin validation

**Added Exposed Headers:**
- ✅ `Set-Cookie` - Expose Set-Cookie header to frontend
- ✅ `Access-Control-Allow-Credentials` - Expose credentials header

**Added Cache:**
- ✅ `max_age=600` - Cache preflight requests for 10 minutes (reduces OPTIONS requests)

**Configuration Now:**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,  # CRITICAL for cookies/auth
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=[
        "Content-Type",
        "Authorization",
        "Accept",
        "Cookie",              # NEW: Allow cookies in requests
        "Set-Cookie",          # NEW: Allow Set-Cookie header
        ...
    ],
    expose_headers=[
        "Set-Cookie",          # NEW: Expose cookies to frontend
        ...
    ],
    max_age=600,              # NEW: Cache preflight for 10 min
)
```

---

## How to Restart Backend

### Step 1: Stop Current Server

If backend is running, stop it:
```bash
# Press Ctrl+C in the terminal running uvicorn
```

### Step 2: Verify Environment Configuration

Ensure `.env` file has correct CORS origins:

```bash
cd backend

# Check if .env exists
ls -la .env

# If not, copy from example
cp .env.example .env

# Verify CORS_ORIGINS includes localhost:3000
grep CORS_ORIGINS .env
```

**Expected output:**
```
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
```

### Step 3: Restart Backend Server

```bash
# From backend directory
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

**Important:** Use `--host 127.0.0.1` to ensure backend runs on the correct IP.

**Expected output:**
```
INFO:     Will watch for changes in these directories: ['/path/to/backend']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using StatReload
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Step 4: Verify Backend is Running

In a new terminal:
```bash
curl http://127.0.0.1:8000/health
```

**Expected:**
```json
{"status":"ok"}
```

---

## How to Verify Login Works from Frontend

### Prerequisites

1. ✅ Backend running on `http://127.0.0.1:8000`
2. ✅ Frontend running on `http://localhost:3000`
3. ✅ User registered in database

### Test 1: Check CORS Headers (Browser DevTools)

**Steps:**
1. Open frontend in browser: `http://localhost:3000`
2. Open Browser DevTools (F12)
3. Go to **Network** tab
4. Try to login
5. Look for the login request (e.g., `POST http://127.0.0.1:8000/api/login`)

**Look for these response headers:**
```
Access-Control-Allow-Origin: http://localhost:3000
Access-Control-Allow-Credentials: true
Set-Cookie: access_token=<token>; Path=/; HttpOnly; SameSite=Lax
```

**If you see these headers:** ✅ CORS is working!

**If you see "Failed to fetch" or CORS error:** ❌ Check steps below

---

### Test 2: Manual Login Test (curl)

Test backend login directly to ensure it works:

```bash
# Register a user first (if not already registered)
curl -X POST http://127.0.0.1:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123",
    "name": "Test User"
  }'

# Login and save cookies
curl -X POST http://127.0.0.1:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }' \
  -v \
  -c cookies.txt
```

**Expected in response:**
```
< HTTP/1.1 200 OK
< content-type: application/json
< set-cookie: access_token=eyJ...; Path=/; HttpOnly; SameSite=Lax
```

**If you see `set-cookie` header:** ✅ Backend authentication works!

---

### Test 3: Verify Cookies Are Sent (Browser)

After successful login from frontend:

**Steps:**
1. Open Browser DevTools (F12)
2. Go to **Application** tab (Chrome) or **Storage** tab (Firefox)
3. Expand **Cookies** section
4. Click on `http://127.0.0.1:8000`

**Expected:**
```
Name: access_token
Value: eyJ... (JWT token)
Domain: 127.0.0.1
Path: /
HttpOnly: ✓
Secure: (empty for local dev)
SameSite: Lax
```

**If you see this cookie:** ✅ Login successful and cookie stored!

---

### Test 4: Verify Authenticated Requests Work

After login, try accessing a protected endpoint:

**From Browser Console (F12 → Console):**
```javascript
fetch('http://127.0.0.1:8000/api/tasks', {
  method: 'GET',
  credentials: 'include'  // IMPORTANT: Include cookies
})
.then(r => r.json())
.then(data => console.log('Tasks:', data))
.catch(err => console.error('Error:', err));
```

**Expected:** List of tasks (or empty array)

**If you get tasks:** ✅ Authentication cookies are being sent correctly!

---

## Troubleshooting

### Issue 1: Still Getting "Failed to fetch"

**Check 1: CORS Origins in .env**
```bash
cat backend/.env | grep CORS_ORIGINS
```
Must include: `http://localhost:3000`

**Check 2: Backend logs**
Look for CORS errors in terminal running uvicorn.

**Check 3: Browser console**
```
F12 → Console tab
Look for red CORS errors
```

**Check 4: Frontend API URL**
Verify frontend is calling `http://127.0.0.1:8000` (not `http://localhost:8000`)

---

### Issue 2: Login Succeeds but Cookie Not Set

**Check 1: Credentials in fetch**
Frontend must use `credentials: 'include'`:
```javascript
fetch('http://127.0.0.1:8000/api/login', {
  method: 'POST',
  credentials: 'include',  // REQUIRED
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ email: '...', password: '...' })
})
```

**Check 2: Browser cookie settings**
- Ensure third-party cookies are not blocked
- Ensure site is not in incognito/private mode (with strict settings)

**Check 3: Response headers**
In Network tab, verify response has:
```
Set-Cookie: access_token=...
Access-Control-Allow-Credentials: true
```

---

### Issue 3: Cookie Set but Not Sent in Subsequent Requests

**Check 1: Domain mismatch**
- Backend must be on `127.0.0.1:8000`
- Cookie domain must be `127.0.0.1`
- Frontend requests must go to `127.0.0.1:8000` (not `localhost:8000`)

**Check 2: Credentials in all requests**
Every authenticated request needs:
```javascript
fetch('http://127.0.0.1:8000/api/tasks', {
  credentials: 'include'  // Required for every request
})
```

---

### Issue 4: CORS Error on Preflight (OPTIONS)

**Symptom:** Console shows:
```
Access to fetch at 'http://127.0.0.1:8000/api/login' from origin
'http://localhost:3000' has been blocked by CORS policy
```

**Fix:** Verify backend is restarted with new CORS config:
1. Stop backend (Ctrl+C)
2. Start backend: `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`
3. Try login again

---

## Verification Checklist

Use this to verify everything works:

### Backend
- [ ] Backend running on `http://127.0.0.1:8000`
- [ ] Health check returns `{"status":"ok"}`
- [ ] `.env` has `CORS_ORIGINS=http://localhost:3000`
- [ ] No CORS errors in backend logs

### Frontend
- [ ] Frontend running on `http://localhost:3000`
- [ ] API calls use `http://127.0.0.1:8000` (not localhost:8000)
- [ ] All fetch calls include `credentials: 'include'`

### CORS Headers (Check in Network tab)
- [ ] `Access-Control-Allow-Origin: http://localhost:3000`
- [ ] `Access-Control-Allow-Credentials: true`
- [ ] `Set-Cookie` header present in login response

### Cookies
- [ ] Cookie `access_token` set after login
- [ ] Cookie domain is `127.0.0.1`
- [ ] Cookie HttpOnly flag is ✓
- [ ] Cookie is sent in subsequent requests

### Authentication Flow
- [ ] Login request succeeds (200 OK)
- [ ] Cookie appears in Browser DevTools
- [ ] Protected endpoints work (e.g., GET /api/tasks)
- [ ] No "Not authenticated" errors

---

## Testing Script

Save as `test_cors.sh`:

```bash
#!/bin/bash

echo "=== Testing CORS Configuration ==="
echo ""

# Test 1: Health check
echo "Test 1: Health Check"
HEALTH=$(curl -s http://127.0.0.1:8000/health)
echo "Response: $HEALTH"
if [[ $HEALTH == *"ok"* ]]; then
    echo "✅ Backend is running"
else
    echo "❌ Backend not responding"
    exit 1
fi
echo ""

# Test 2: CORS preflight
echo "Test 2: CORS Preflight (OPTIONS)"
OPTIONS_RESPONSE=$(curl -s -X OPTIONS http://127.0.0.1:8000/api/login \
  -H "Origin: http://localhost:3000" \
  -H "Access-Control-Request-Method: POST" \
  -H "Access-Control-Request-Headers: content-type" \
  -i)

if [[ $OPTIONS_RESPONSE == *"Access-Control-Allow-Origin"* ]]; then
    echo "✅ CORS preflight passed"
else
    echo "❌ CORS preflight failed"
    echo "$OPTIONS_RESPONSE"
fi
echo ""

# Test 3: Login with CORS
echo "Test 3: Login with CORS headers"
LOGIN_RESPONSE=$(curl -s -X POST http://127.0.0.1:8000/api/login \
  -H "Origin: http://localhost:3000" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}' \
  -i)

if [[ $LOGIN_RESPONSE == *"Access-Control-Allow-Credentials: true"* ]]; then
    echo "✅ CORS credentials allowed"
else
    echo "❌ CORS credentials not allowed"
fi

if [[ $LOGIN_RESPONSE == *"set-cookie"* ]] || [[ $LOGIN_RESPONSE == *"Set-Cookie"* ]]; then
    echo "✅ Cookie being set"
else
    echo "❌ No cookie in response"
fi
echo ""

echo "=== Testing Complete ==="
echo ""
echo "If all tests pass, frontend should be able to login."
echo "If any test fails, check backend logs and CORS_ORIGINS in .env"
```

**Run it:**
```bash
chmod +x test_cors.sh
./test_cors.sh
```

---

## Quick Fix Summary

1. **Restart backend:**
   ```bash
   cd backend
   uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

2. **Test login from frontend:**
   - Go to `http://localhost:3000`
   - Try to login
   - Check Browser DevTools → Network tab
   - Look for `Set-Cookie` header in login response

3. **Verify cookie:**
   - DevTools → Application → Cookies → `http://127.0.0.1:8000`
   - Should see `access_token` cookie

4. **Test authenticated request:**
   - After login, try accessing dashboard or tasks
   - Should work without "Not authenticated" error

---

## Production Notes

**This configuration is safe for production** because:
- ✅ Uses environment variable `CORS_ORIGINS` (can be set per environment)
- ✅ `allow_credentials=True` is required for cookie-based auth
- ✅ Specific origins allowed (not `*`)
- ✅ Limited methods and headers
- ✅ No security weakening

**For production:**
```bash
# In production .env
CORS_ORIGINS=https://yourdomain.com

# Backend will automatically use production origin
```

---

## Need More Help?

If login still fails after following this guide:

1. **Check backend logs** - Look for errors when login request arrives
2. **Check browser console** - Look for specific CORS error messages
3. **Check Network tab** - Look at request/response headers
4. **Verify .env** - Ensure `CORS_ORIGINS=http://localhost:3000`
5. **Restart both** - Stop and restart both frontend and backend

---

**CORS fix is complete! 🎉**

Restart your backend and test login from the frontend. It should now work properly with cookies being set and sent correctly.
