# Phase III: Todo AI Chatbot

A full-stack todo application with AI-powered natural language task management using **Mistral AI via OpenRouter** and Model Context Protocol (MCP) tools.

## Features

### Phase II (Existing)
- ✅ User authentication with Better Auth
- ✅ CRUD operations for tasks
- ✅ Task categories, priorities, and subtasks
- ✅ Drag-and-drop task reordering
- ✅ Responsive design with Tailwind CSS

### Phase III (New)
- 🤖 AI-powered chatbot with **Mistral AI** (FREE)
- 💬 Conversation persistence and history
- 🔧 MCP tools for task operations
- 🎨 Professional chat UI
- 🔒 Stateless design with JWT-based user isolation
- 🌐 OpenRouter integration for flexible AI provider selection

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLModel** - Type-safe database operations
- **Neon PostgreSQL** - Serverless PostgreSQL (required)
- **OpenRouter** - Unified AI API gateway
- **Mistral AI** - Free, powerful language model
- **MCP SDK** - Model Context Protocol tools
- **Alembic** - Database migrations

### Frontend
- **Next.js 16+** - React framework with App Router
- **Better Auth** - Authentication system
- **Tailwind CSS** - Utility-first styling
- **TypeScript** - Type safety

## Environment Variables

### Backend Configuration

Copy `backend/.env.example` to `backend/.env` and configure:

```bash
# Database (Neon PostgreSQL - required)
# Get your URL from https://neon.tech (include ?sslmode=require)
DATABASE_URL=postgresql://user:pass@host/neondb?sslmode=require

# Authentication (MUST match frontend)
BETTER_AUTH_SECRET=your_strong_secret_here  # Generate with: openssl rand -hex 32

# OpenRouter (Required for AI chatbot - FREE)
OPENROUTER_API_KEY=sk-or-v1-your-key-here  # Get from https://openrouter.ai/keys
OPENROUTER_MODEL=mistralai/mistral-small-3.1-24b-instruct:free
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1

# Optional
MCP_SERVER_PORT=8001
```

### Frontend Configuration

Copy `frontend/.env.local.example` to `frontend/.env.local` and configure:

```bash
# Backend API
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api

# Authentication (MUST match backend)
BETTER_AUTH_SECRET=your_strong_secret_here  # Same as backend

# Better Auth
BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_TRUST_HOST=true
```

### Security Notes

1. **Generate Strong Secrets**: Use `openssl rand -hex 32` to generate secure secrets
2. **Match Secrets**: `BETTER_AUTH_SECRET` must be identical in backend and frontend
3. **Never Commit**: Add `.env` and `.env.local` to `.gitignore` (already configured)
4. **OpenRouter API Key**: Get your FREE key from https://openrouter.ai/keys
5. **Database**: Use Neon PostgreSQL; set DATABASE_URL in backend/.env (see .env.example)

## Quick Start

### Prerequisites
- Node.js 18+ and npm/yarn
- Python 3.8+ and pip
- OpenRouter API key (FREE - get from https://openrouter.ai/keys)

### 1. Clone and Setup
```bash
git clone <repository-url>
cd todo-phase3
```

### 2. Backend Setup
```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env: set DATABASE_URL (Neon), OPENROUTER_API_KEY, and secrets

# Start development server
python start_server.py
```

### 3. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.local.example .env.local
# Edit .env.local with your actual values

# Start development server
npm run dev
```

### 4. Access Application
- **Frontend**: http://localhost:3000
- **Chat Interface**: http://localhost:3000/chat
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## OpenRouter Setup

### Get Your FREE API Key

1. Visit: **https://openrouter.ai/keys**
2. Sign up (free)
3. Create API key
4. Copy the key (starts with `sk-or-v1-...`)
5. Update `backend/.env`:
   ```env
   OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here
   ```

### Why OpenRouter + Mistral?

- ✅ **FREE**: Mistral Small model is completely free
- ✅ **No Quota Issues**: Unlike OpenAI free tier
- ✅ **Fast**: Optimized for speed
- ✅ **Powerful**: 24B parameter model
- ✅ **Flexible**: Easy to switch models

See `OPENROUTER_SETUP.md` for detailed instructions.

## Development Workflow

### Starting the Backend

**✅ CORRECT WAY:**
```bash
cd backend
python start_server.py
```

**❌ WRONG WAY:**
```bash
python -m uvicorn app.main:app --reload  # This will fail!
```

### Database (Neon)
**Tables are created automatically** when you start the backend. No need to run Alembic for normal use.

```bash
cd backend
python start_server.py   # connects to Neon and creates tables on startup
```

Check the console for: `Database connection OK | tables created or already present`.

**Optional – Alembic** (only if you change schema later):
```bash
cd backend
alembic revision --autogenerate -m "Description"
alembic upgrade head
```

### Running Tests
```bash
# Test OpenRouter integration
python test_openrouter.py

# Test chatbot
python test_final_ai_integration.py

# Frontend tests
cd frontend
npm test
```

### Phase III Chat Features

The AI chatbot supports natural language commands:
- **Create tasks**: "I need to buy groceries tomorrow"
- **List tasks**: "What do I need to do today?"
- **Complete tasks**: "I finished the grocery shopping"
- **Update tasks**: "Change that task to buy organic groceries"
- **Get help**: "How am I doing with my tasks?"

## Project Structure

```
todo-phase3/
├── backend/                 # FastAPI backend
│   ├── src/app/
│   │   ├── api/            # API routes
│   │   ├── models/         # SQLModel classes
│   │   ├── services/       # Business logic & AI integration
│   │   └── core/           # Configuration
│   ├── start_server.py     # Server startup script
│   └── requirements.txt
├── frontend/               # Next.js frontend
│   ├── src/
│   │   ├── app/           # App Router pages
│   │   ├── components/    # React components
│   │   └── lib/           # API clients
│   └── package.json
├── OPENROUTER_SETUP.md    # OpenRouter setup guide
├── MIGRATION_TO_OPENROUTER.md  # Migration details
└── START_BACKEND.md       # Backend startup guide
```

## Documentation

- **OpenRouter Setup**: `OPENROUTER_SETUP.md`
- **Migration Guide**: `MIGRATION_TO_OPENROUTER.md`
- **Backend Start**: `START_BACKEND.md`
- **Quick Summary**: `OPENROUTER_SUMMARY.md`

## Contributing

1. Follow the spec-driven development workflow
2. Update specifications before implementation
3. Run tests before submitting changes
4. Use conventional commit messages

## License

MIT License - see LICENSE file for details