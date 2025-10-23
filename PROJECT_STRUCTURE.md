# 📁 Project Structure Documentation

## Overview

This document provides a comprehensive overview of the Exam Helper project structure, explaining the purpose of each major component.

## Root Directory

```
academic_helper/
├── .env                    # Environment variables (Ollama model config)
├── .gitignore             # Git ignore patterns
├── .dockerignore          # Docker ignore patterns
├── docker-compose.yml     # Multi-container orchestration
├── start.sh              # Convenient startup script
├── README.md             # Full project documentation
├── QUICKSTART.md         # Quick start guide
└── PROJECT_STRUCTURE.md  # This file
```

## Backend Structure (`/backend`)

The Python FastAPI application with AI/ML capabilities.

```
backend/
├── Dockerfile            # Backend container definition
├── requirements.txt      # Python dependencies
└── app/
    ├── __init__.py
    ├── main.py          # FastAPI app initialization & routing
    ├── worker.py        # Celery worker configuration
    │
    ├── core/            # Core configuration
    │   ├── __init__.py
    │   └── config.py    # Settings and environment variables
    │
    ├── api/             # API endpoints
    │   └── v1/
    │       ├── documents.py  # Document upload/management
    │       ├── chat.py       # WebSocket chat endpoint
    │       └── jobs.py       # Background job management
    │
    ├── models/          # Data models
    │   ├── __init__.py
    │   └── schemas.py   # Pydantic request/response models
    │
    ├── services/        # Business logic
    │   ├── document_processor.py  # OCR, text extraction, chunking
    │   ├── rag_service.py        # RAG implementation with ChromaDB
    │   └── format_replicator.py  # Handwriting style (stub)
    │
    └── tasks/           # Celery background tasks
        ├── document_tasks.py     # Document processing jobs
        └── generation_tasks.py   # Answer generation jobs
```

### Backend Key Components

- **FastAPI**: Modern async web framework
- **Celery**: Distributed task queue for long-running operations
- **ChromaDB**: Vector database for semantic search
- **LangChain**: LLM orchestration framework
- **Ollama**: Local LLM inference engine
- **PyMuPDF**: PDF text extraction
- **Tesseract**: OCR for scanned documents
- **ReportLab**: PDF generation

## Frontend Structure (`/frontend`)

The React TypeScript application with modern UI/UX.

```
frontend/
├── Dockerfile           # Frontend container (dev server)
├── nginx.conf          # Nginx config for production
├── package.json        # npm dependencies
├── tsconfig.json       # TypeScript configuration
├── tailwind.config.js  # Tailwind CSS configuration
├── vite.config.ts      # Vite bundler configuration
│
├── public/             # Static assets
│
└── src/
    ├── main.tsx        # React app entry point
    ├── App.tsx         # Root component with routing
    ├── index.css       # Global styles & Tailwind imports
    │
    ├── components/     # React components
    │   ├── ui/        # Reusable UI components
    │   │   ├── Button.tsx
    │   │   ├── Card.tsx
    │   │   └── Input.tsx
    │   ├── ChatInterface.tsx      # Mode 1: Chat UI
    │   ├── FileUploader.tsx       # Drag-and-drop upload
    │   └── GenerateAnswers.tsx    # Mode 2: Generation UI
    │
    ├── pages/          # Page components
    │   ├── LandingPage.tsx   # Marketing/hero page
    │   └── DashboardPage.tsx # Main application interface
    │
    ├── hooks/          # Custom React hooks
    │   └── useWebSocket.ts   # WebSocket connection management
    │
    ├── lib/            # Utilities
    │   ├── utils.ts    # Helper functions
    │   └── api.ts      # API client functions
    │
    └── store/          # State management
        └── useStore.ts # Zustand global state
```

### Frontend Key Technologies

- **React 19**: Latest React with TypeScript
- **Vite**: Lightning-fast build tool
- **Tailwind CSS**: Utility-first styling
- **Framer Motion**: Declarative animations
- **Zustand**: Lightweight state management
- **React Router**: Client-side routing
- **React Dropzone**: File upload handling
- **Lucide React**: Beautiful icon library

## Data Directory (`/data`)

Persistent storage for application data.

```
data/
├── uploads/        # Uploaded PDF documents
├── vector_store/   # ChromaDB vector embeddings
└── generated/      # Generated answer PDFs
```

**Note**: This directory is mounted as a Docker volume for persistence.

## Docker Services

### Service Architecture

```yaml
services:
  frontend:   # React dev server (Port 5173)
  backend:    # FastAPI server (Port 8000)
  worker:     # Celery background worker
  redis:      # Message broker (Port 6379)
  ollama:     # LLM inference (Port 11434)
```

### Service Dependencies

```
frontend → backend → redis
                 → ollama
worker → redis
       → ollama
```

## API Architecture

### REST Endpoints

- `POST /api/v1/upload` - Upload documents
- `GET /api/v1/documents` - List documents
- `DELETE /api/v1/documents/{id}` - Delete document
- `POST /api/v1/generate-answers` - Start generation job
- `GET /api/v1/jobs/{id}/status` - Check job status
- `GET /api/v1/generated-documents` - List outputs

### WebSocket Endpoint

- `WS /api/v1/ws/chat` - Real-time chat streaming

## Data Flow

### Mode 1: Chat Flow

```
User Input → WebSocket → FastAPI → RAG Service → ChromaDB
                                                ↓
                                             Ollama LLM
                                                ↓
                                    Streaming Response → User
```

### Mode 2: Generation Flow

```
User Request → FastAPI → Celery Task → Redis Queue
                                          ↓
                                       Worker
                                          ↓
                              Document Processing
                                          ↓
                                    RAG Service
                                          ↓
                                    Ollama LLM
                                          ↓
                                    PDF Generation
                                          ↓
                                    Status Updates → User
```

## Technology Stack Summary

### Backend
- Python 3.11
- FastAPI (Web Framework)
- Celery (Task Queue)
- Redis (Message Broker)
- ChromaDB (Vector Database)
- LangChain (LLM Framework)
- Ollama (LLM Runtime)
- PyMuPDF (PDF Processing)
- Tesseract (OCR)

### Frontend
- Node.js 20
- React 19
- TypeScript
- Vite
- Tailwind CSS
- Framer Motion
- Zustand
- React Router

### Infrastructure
- Docker & Docker Compose
- Nginx (Production)

## File Naming Conventions

- **Python**: `snake_case.py`
- **TypeScript/React**: `PascalCase.tsx` for components, `camelCase.ts` for utilities
- **Config files**: `lowercase.config.js`
- **Documentation**: `UPPERCASE.md`

## Development Workflow

1. **Start Services**: `docker-compose up`
2. **Backend Changes**: Auto-reload via `--reload` flag
3. **Frontend Changes**: Hot Module Replacement (HMR) via Vite
4. **View Logs**: `docker-compose logs -f [service]`
5. **Rebuild**: `docker-compose up --build`

## Port Allocations

- **5173**: Frontend (Vite Dev Server)
- **8000**: Backend (FastAPI)
- **6379**: Redis
- **11434**: Ollama

## Environment Variables

Located in `.env`:
- `OLLAMA_MODEL`: LLM model to use (default: llama3.1:8b)

## Future Enhancements

Potential areas for expansion:
- User authentication & sessions
- Multiple conversation threads
- Document sharing
- Advanced handwriting synthesis
- Multi-language support
- Cloud deployment configs
- Kubernetes manifests
- CI/CD pipelines
- Comprehensive test suites

---

For more details, see `README.md` and `QUICKSTART.md`.

