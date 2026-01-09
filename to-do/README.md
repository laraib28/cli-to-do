# Todo Application - Complete Project

A full-featured todo application with both CLI (Phase-I) and web (Phase-II) interfaces.

## Project Overview

This project demonstrates a two-phase implementation approach:

- **Phase-I**: Command-line todo application (in-memory, single-user)
- **Phase-II**: Full-stack web application (persistent, multi-user)

## Phase-I: CLI Todo App

**Location**: `src/`

**Features**:
- Add, view, update, delete tasks
- Task priorities (high/medium/low)
- In-memory storage
- Python standard library only

**Running**:
```bash
python src/main.py
```

See `src/README.md` for details.

## Phase-II: Web Todo App (MVP)

**Location**: `backend/` and `frontend/`

**Features**:
- User authentication (register/login)
- Personal task dashboard
- Create tasks with priority
- Toggle task completion
- Multi-user with user isolation
- Persistent storage (PostgreSQL)

### Tech Stack

**Backend**:
- FastAPI 0.104+
- SQLModel (ORM)
- Neon Serverless PostgreSQL
- JWT authentication
- Python 3.11+

**Frontend**:
- Next.js 16+ (App Router)
- React 19+
- TypeScript
- Tailwind CSS

### Quick Start

#### Prerequisites
- Python 3.11+
- Node.js 20+
- Neon PostgreSQL account

#### Backend Setup

1. Create Neon database and get connection string

2. Setup backend:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env:
# - Add your Neon DATABASE_URL
# - Generate JWT secret: openssl rand -hex 32
```

4. Run backend:
```bash
uvicorn app.main:app --reload
```

Backend API: http://localhost:8000
API Docs: http://localhost:8000/docs

#### Frontend Setup

1. Install dependencies:
```bash
cd frontend
npm install
```

2. Configure environment:
```bash
cp .env.example .env.local
# Edit .env.local with backend URL (default: http://localhost:8000/api)
```

3. Run frontend:
```bash
npm run dev
```

Frontend: http://localhost:3000

### MVP Features Implemented

✅ **User Registration** (US1)
- Email and password registration
- JWT token issuance
- Automatic login after registration

✅ **User Login** (US2)
- Email/password authentication
- JWT cookie storage (httpOnly)
- Logout functionality

✅ **Dashboard** (US3)
- View personal tasks only (user isolation)
- Empty state for new users
- Sorted by creation date

✅ **Create Tasks** (US4)
- Title (required, max 200 chars)
- Description (optional, max 2000 chars)
- Priority (high/medium/low)
- Immediate dashboard update

### User Journey

1. **Register**: Navigate to http://localhost:3000/register
   - Enter email and password (min 8 characters)
   - Automatically logged in and redirected to dashboard

2. **Create Task**: Click "Add Task" on dashboard
   - Enter title, description, priority
   - Task appears immediately in list

3. **Toggle Completion**: Click checkbox next to task
   - Task shows strikethrough when complete

4. **Logout**: Click "Logout" in navbar
   - Redirected to login page

5. **Login Again**: Navigate to http://localhost:3000/login
   - Enter credentials
   - See previously created tasks (persistence)

### Security Features

- Password hashing (bcrypt, cost factor 12)
- JWT tokens in httpOnly cookies (XSS protection)
- User isolation at database level (user_id filtering)
- CORS configuration
- Input validation (frontend and backend)
- SQL injection prevention (parameterized queries)

### Architecture

```
┌──────────────┐         ┌──────────────┐         ┌───────────────┐
│   Next.js    │  HTTP   │   FastAPI    │   SQL   │  PostgreSQL   │
│   Frontend   ├────────►│   Backend    ├────────►│    (Neon)     │
│  (Port 3000) │ +Cookie │  (Port 8000) │         │               │
└──────────────┘         └──────────────┘         └───────────────┘
```

### API Endpoints

**Authentication**:
- `POST /api/auth/register` - Register user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user

**Tasks** (all require authentication):
- `GET /api/tasks` - Get user's tasks
- `POST /api/tasks` - Create task
- `PUT /api/tasks/{id}` - Update task
- `PATCH /api/tasks/{id}/toggle` - Toggle completion
- `DELETE /api/tasks/{id}` - Delete task

### Project Structure

```
to-do/
├── src/                    # Phase-I CLI (unchanged)
├── backend/                # Phase-II Backend
│   ├── app/
│   │   ├── models.py       # SQLModel models
│   │   ├── schemas.py      # Pydantic schemas
│   │   ├── auth.py         # JWT & password hashing
│   │   ├── dependencies.py # get_current_user
│   │   ├── main.py         # FastAPI app
│   │   └── routers/
│   │       ├── auth.py     # Auth endpoints
│   │       └── tasks.py    # Task endpoints
│   └── requirements.txt
├── frontend/               # Phase-II Frontend
│   ├── app/
│   │   ├── register/page.tsx
│   │   ├── login/page.tsx
│   │   └── dashboard/page.tsx
│   ├── components/
│   │   ├── Navbar.tsx
│   │   ├── TaskForm.tsx
│   │   └── TaskList.tsx
│   ├── lib/
│   │   ├── api.ts          # API client
│   │   └── types.ts        # TypeScript types
│   └── package.json
└── specs/                  # Planning documents
    ├── 001-cli-todo-app/   # Phase-I spec
    └── 002-phase2-web/     # Phase-II spec
```

### Testing

**Manual Testing Checklist**:

1. **User Isolation**:
   - Register User A, create tasks
   - Register User B in different browser/incognito
   - Verify User B cannot see User A's tasks

2. **Authentication Flow**:
   - Register → auto-login → dashboard
   - Logout → redirect to login
   - Login → dashboard with tasks

3. **Task Management**:
   - Create task with different priorities
   - Toggle completion (checkbox)
   - Verify persistence (refresh page)

4. **Error Handling**:
   - Duplicate email registration
   - Wrong password login
   - Empty task title

### Development

**Backend**:
```bash
# Run with auto-reload
uvicorn app.main:app --reload

# Check database tables
# Connect to Neon via web console or psql
```

**Frontend**:
```bash
# Development
npm run dev

# Build
npm run build

# Production
npm start
```

### Future Enhancements (Not in MVP)

- Task update/edit
- Task deletion with confirmation
- Filter tasks by status/priority
- Sort tasks
- Password reset
- OAuth integration
- Mobile app

### Documentation

See `specs/002-phase2-web/` for detailed planning:
- `spec.md` - Feature specification
- `plan.md` - Implementation plan
- `tasks.md` - Task breakdown
- `research.md` - Technology decisions
- `data-model.md` - Database schema
- `quickstart.md` - Setup guide
- `contracts/api-spec.md` - API specification

### License

MIT
