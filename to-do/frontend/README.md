# Frontend - Phase-II Todo Application

Next.js 16 frontend with TypeScript and Tailwind CSS.

## Setup

### Prerequisites
- Node.js 20+
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Configure environment:
```bash
cp .env.example .env.local
# Edit .env.local with backend API URL
```

### Running

Start the development server:
```bash
npm run dev
```

Application: http://localhost:3000

## Project Structure

```
frontend/
├── app/                    # Next.js App Router
│   ├── layout.tsx         # Root layout
│   ├── page.tsx           # Landing page
│   ├── register/
│   │   └── page.tsx       # Registration page
│   ├── login/
│   │   └── page.tsx       # Login page
│   └── dashboard/
│       └── page.tsx       # Dashboard
├── components/            # React components
│   ├── TaskList.tsx
│   ├── TaskItem.tsx
│   ├── TaskForm.tsx
│   └── Navbar.tsx
├── lib/                   # Utilities
│   ├── api.ts            # API client
│   ├── auth.ts           # Auth helpers
│   └── types.ts          # TypeScript types
├── middleware.ts          # Route protection
└── package.json
```

## Features

- User registration and login
- Personal task dashboard
- Create, update, delete tasks
- Toggle task completion
- User isolation (multi-user support)

## Development

```bash
npm run dev     # Development server
npm run build   # Production build
npm run start   # Production server
npm run lint    # ESLint
```
