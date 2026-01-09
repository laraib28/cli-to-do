# DEV-ONLY Testing Guide for Chat Endpoint

## ⚠️ WARNING: Development Mode Only

This guide uses a **DEV-ONLY authentication bypass** that is **ONLY active when `ENVIRONMENT=development`**.

**Production behavior is unchanged** - full JWT authentication is always required in production.

---

## What Was Added

### 1. Dev-Only Dependency (`get_dev_or_current_user`)

**Location:** `backend/app/dependencies.py:50-118`

**Behavior:**
- **`ENVIRONMENT=development`** → Returns fixed dev user (id=1) without authentication
- **`ENVIRONMENT=production`** → Requires full JWT authentication (same as before)

**Dev User Details:**
- ID: 1
- Email: `dev@local.test`
- Name: "DEV USER (Local Testing Only)"
- Auto-created on first request if doesn't exist

### 2. Chat Router Update

**Location:** `backend/app/routers/chat.py:7,19`

**Change:**
```python
# Before (production-only):
from app.dependencies import get_current_user
current_user: User = Depends(get_current_user)

# After (dev bypass enabled):
from app.dependencies import get_dev_or_current_user
current_user: User = Depends(get_dev_or_current_user)
```

**Impact:**
- `/api/chat` endpoint now uses dev bypass in development mode
- All other endpoints still require authentication
- Production mode: no change, full auth required

---

## How to Restart Backend

### Option 1: Using uvicorn

```bash
# Stop existing server (Ctrl+C if running)

# Navigate to backend directory
cd backend

# Ensure .env file exists and has ENVIRONMENT=development
cp .env.example .env  # If .env doesn't exist

# Verify ENVIRONMENT setting
grep ENVIRONMENT .env
# Should show: ENVIRONMENT=development

# Start server
uvicorn app.main:app --reload

# Server should start on http://localhost:8000
# Watch for: "Application startup complete"
```

### Option 2: With specific host/port

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Verify Server Started

```bash
# Health check
curl http://localhost:8000/health

# Expected response:
# {"status":"ok"}
```

---

## Testing with curl (No Authentication Required)

### Test 1: Simple Greeting

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}' \
  | jq
```

**Expected Response:**
```json
{
  "message": "Hello! I'm here to help you manage your todo tasks. You can ask me to create, update, complete, delete, or show tasks. What would you like to do?",
  "metadata": null
}
```

---

### Test 2: Create a Task

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Add buy milk with high priority"}' \
  | jq
```

**Expected Response:**
```json
{
  "message": "I've created a new task: 'buy milk' with high priority.",
  "metadata": {
    "action": "task_created",
    "task_id": 1
  }
}
```

---

### Test 3: List Tasks

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Show my tasks"}' \
  | jq
```

**Expected Response:**
```json
{
  "message": "You have 1 task:\n1. buy milk (ID: 1, Priority: high, Status: incomplete)",
  "metadata": {
    "action": "tasks_listed",
    "count": 1
  }
}
```

---

### Test 4: Update a Task

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Change buy milk to buy almond milk"}' \
  | jq
```

**Expected Response:**
```json
{
  "message": "I've updated the task to 'buy almond milk'.",
  "metadata": {
    "action": "task_updated",
    "task_id": 1
  }
}
```

---

### Test 5: Mark Task Complete

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Mark buy almond milk as done"}' \
  | jq
```

**Expected Response:**
```json
{
  "message": "I've marked 'buy almond milk' as complete.",
  "metadata": {
    "action": "task_completed",
    "task_id": 1
  }
}
```

---

### Test 6: Delete a Task

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Delete the buy almond milk task"}' \
  | jq
```

**Expected Response:**
```json
{
  "message": "I've deleted the task 'buy almond milk'.",
  "metadata": {
    "action": "task_deleted",
    "task_id": 1
  }
}
```

---

### Test 7: Multi-Turn Conversation

```bash
# Turn 1: Create task
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Add buy groceries"}' | jq

# Turn 2: Update it (AI should understand "it" refers to the task)
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Make it high priority"}' | jq

# Turn 3: Complete it
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Mark it as done"}' | jq
```

---

## Verification: Dev User Created

After first request, verify dev user exists:

```bash
# Connect to database (if using psql)
psql $DATABASE_URL

# Check dev user
SELECT id, email, name FROM users WHERE id = 1;
```

**Expected Result:**
```
 id |      email       |              name
----+------------------+----------------------------------
  1 | dev@local.test   | DEV USER (Local Testing Only)
```

---

## Verification: Conversation History Stored

After sending messages, verify they're stored:

```bash
# Check conversation history
SELECT id, user_id, role, LEFT(content, 50) as content, created_at
FROM conversation_history
WHERE user_id = 1
ORDER BY created_at DESC
LIMIT 5;
```

**Expected Result:**
```
 id | user_id |   role    |                     content                      |       created_at
----+---------+-----------+--------------------------------------------------+------------------------
  5 |       1 | assistant | I've deleted the task 'buy almond milk'.         | 2026-01-04 10:35:00
  4 |       1 | user      | Delete the buy almond milk task                  | 2026-01-04 10:35:00
  3 |       1 | assistant | I've marked 'buy almond milk' as complete.       | 2026-01-04 10:34:00
  2 |       1 | user      | Mark buy almond milk as done                     | 2026-01-04 10:34:00
  1 |       1 | user      | Hello                                            | 2026-01-04 10:33:00
```

---

## Troubleshooting

### Issue: Still getting "Not authenticated"

**Check 1: Verify ENVIRONMENT variable**
```bash
# In backend directory
cat .env | grep ENVIRONMENT
# Should show: ENVIRONMENT=development
```

**Check 2: Restart server after changes**
```bash
# Stop server (Ctrl+C)
# Start again
uvicorn app.main:app --reload
```

**Check 3: Check server logs**
Look for this line when making a request:
```
INFO: 127.0.0.1:xxxxx - "POST /api/chat HTTP/1.1" 200 OK
```
If you see 401, ENVIRONMENT is not set to "development"

---

### Issue: "OpenAI API error"

**Cause:** OPENAI_API_KEY not set or invalid

**Fix:**
```bash
# Check .env file
grep OPENAI_API_KEY .env

# Should have a valid OpenAI API key
# If missing, add it:
echo "OPENAI_API_KEY=sk-your-api-key-here" >> .env

# Restart server
```

---

### Issue: Database connection error

**Cause:** DATABASE_URL not set or database not accessible

**Fix:**
```bash
# Check DATABASE_URL
grep DATABASE_URL .env

# Should point to your PostgreSQL database
# Example: postgresql://user:pass@host:5432/dbname

# Test connection
psql $DATABASE_URL -c "SELECT 1;"
```

---

## Production Mode (Auth Required)

To test with **full authentication** (production mode):

### 1. Set ENVIRONMENT to production

```bash
# Edit .env
echo "ENVIRONMENT=production" > .env
# (or manually change in .env file)

# Restart server
uvicorn app.main:app --reload
```

### 2. Register and login

```bash
# Register user
curl -X POST http://localhost:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123",
    "name": "Test User"
  }'

# Login to get token
curl -X POST http://localhost:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }' \
  -c cookies.txt

# Use token in chat request
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -b cookies.txt \
  -d '{"message": "Hello"}' | jq
```

### 3. Without auth (should fail)

```bash
# This should return 401 in production mode
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'

# Expected:
# {"detail":"Not authenticated"}
```

---

## Quick Test Script

Save this as `test_dev_chat.sh`:

```bash
#!/bin/bash

echo "=== Testing Chat Endpoint (Dev Mode) ==="
echo ""

# Test 1
echo "Test 1: Greeting"
curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}' | jq -r '.message'
echo ""

# Test 2
echo "Test 2: Create task"
curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Add buy milk with high priority"}' | jq -r '.message'
echo ""

# Test 3
echo "Test 3: List tasks"
curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Show my tasks"}' | jq -r '.message'
echo ""

echo "=== All tests completed ==="
```

**Run it:**
```bash
chmod +x test_dev_chat.sh
./test_dev_chat.sh
```

---

## Important Reminders

### ✅ Dev Mode Active
- ✅ No authentication required for `/api/chat`
- ✅ All requests use dev user (id=1)
- ✅ Perfect for curl testing
- ✅ Conversation history saved

### ⚠️ Production Behavior
- ⚠️ Set `ENVIRONMENT=production` to enable auth
- ⚠️ All other endpoints still require auth
- ⚠️ Never deploy with `ENVIRONMENT=development`
- ⚠️ Always use proper JWT auth in production

### 🔒 Security Notes
- 🔒 Dev bypass is clearly marked in code
- 🔒 Only affects `/api/chat` endpoint
- 🔒 Production mode defaults to full auth
- 🔒 ENVIRONMENT defaults to "production" if not set

---

## Next Steps

1. ✅ Restart backend server
2. ✅ Run curl tests (no authentication needed)
3. ✅ Verify dev user created (id=1)
4. ✅ Check conversation history stored
5. ✅ Test multi-turn conversations
6. ✅ Switch to production mode when ready for deployment

---

**Development testing is now enabled! 🎉**

You can test `/api/chat` with simple curl commands without dealing with JWT authentication.
