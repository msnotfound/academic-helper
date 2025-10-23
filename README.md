# 🎓 Exam Helper - AI-Powered Academic Assistant

A full-stack application that combines powerful AI/ML capabilities with a stunning, modern UI to help students with their academic work.

## ✨ Features

### Mode 1: Interactive Chat
- Real-time WebSocket-based chat interface
- RAG (Retrieval Augmented Generation) powered by Ollama
- Chat with your uploaded documents
- Context-aware responses using ChromaDB vector store

### Mode 2: Auto-Generate Answers
- Upload assignment PDFs
- Automatically extract questions
- Generate comprehensive answers using RAG
- Customizable tone (academic, casual, concise)
- Download generated PDFs

## 🏗️ Architecture

### Backend (Python)
- **FastAPI** - Modern, fast web framework
- **Celery** - Distributed task queue for background processing
- **Redis** - Message broker and result backend
- **ChromaDB** - Vector database for embeddings
- **Ollama** - Local LLM inference
- **PyMuPDF & Tesseract** - PDF processing and OCR
- **LangChain** - LLM orchestration

### Frontend (React)
- **Vite** - Lightning-fast build tool
- **React 19** with TypeScript
- **Tailwind CSS** - Utility-first styling
- **Framer Motion** - Smooth animations
- **Zustand** - State management
- **React Router** - Client-side routing

### Infrastructure
- **Docker Compose** - Multi-container orchestration
- **Nginx** - Production-ready web server (for builds)

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- At least 8GB RAM (for Ollama model)
- 10GB free disk space

### Installation

1. **Clone the repository**
   ```bash
   cd academic_helper
   ```

2. **Set up environment variables**
   ```bash
   # The .env file is already created with defaults
   # Edit if you want to use a different model
   cat .env
   ```

3. **Start all services**
   ```bash
   docker-compose up --build
   ```

   This will start:
   - Frontend (React) at http://localhost:5173
   - Backend (FastAPI) at http://localhost:8000
   - Ollama at http://localhost:11434
   - Redis at http://localhost:6379

4. **Wait for Ollama to download the model**
   The first startup will take several minutes as Ollama downloads the LLM model (llama3.1:8b, ~4.7GB).

5. **Access the application**
   Open your browser to http://localhost:5173

## 📖 Usage

### 1. Upload Documents
- Navigate to the Dashboard
- Select "Generate Mode" 
- Drag and drop PDF files or click to browse
- Wait for documents to be processed (OCR, chunking, embedding)

### 2. Chat Mode
- Switch to "Chat Mode"
- Ask questions about your uploaded documents
- Get real-time, streaming responses
- The AI uses RAG to provide context-aware answers

### 3. Generate Answers
- Switch to "Generate Mode"
- Upload an assignment PDF
- Select the document
- Choose your preferred tone
- Click "Generate Answers"
- Monitor progress in real-time
- Download the generated PDF when complete

## 🛠️ Development

### Backend Development

```bash
# Enter backend container
docker-compose exec backend bash

# Run tests (when implemented)
pytest

# Check logs
docker-compose logs -f backend
docker-compose logs -f worker
```

### Frontend Development

```bash
# Enter frontend container
docker-compose exec frontend sh

# The dev server auto-reloads on changes
# View at http://localhost:5173
```

### API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📁 Project Structure

```
academic_helper/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # API endpoints
│   │   ├── core/            # Config & settings
│   │   ├── models/          # Pydantic models
│   │   ├── services/        # Business logic
│   │   └── tasks/           # Celery tasks
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── hooks/           # Custom hooks
│   │   ├── lib/             # Utilities
│   │   └── store/           # State management
│   ├── Dockerfile
│   └── package.json
├── data/                    # Persistent data
│   ├── uploads/             # Uploaded PDFs
│   ├── vector_store/        # ChromaDB data
│   └── generated/           # Generated PDFs
├── docker-compose.yml
└── .env
```

## 🎨 UI/UX Features

- **Awwwards-level design** with smooth animations
- **Glassmorphism effects** for modern aesthetic
- **Real-time progress tracking** for long-running tasks
- **Responsive design** for all screen sizes
- **WebSocket streaming** for instant feedback
- **Drag-and-drop** file uploads
- **Toast notifications** for user feedback

## 🔧 Configuration

### Environment Variables

Edit `.env` to customize:

```bash
OLLAMA_MODEL=llama3.1:8b    # Change to use different models
```

Available models:
- `llama3.1:8b` - Balanced (default)
- `llama3.1:70b` - More powerful (requires 40GB+ RAM)
- `mistral` - Faster, smaller
- See more at https://ollama.ai/library

## 📊 Performance

- **Document Processing**: ~5-10 seconds per PDF page
- **Chat Response Time**: 1-3 seconds (streaming)
- **Answer Generation**: 30-120 seconds depending on complexity
- **Embedding Generation**: ~1 second per chunk

## 🐛 Troubleshooting

### Ollama fails to start
- Ensure you have enough RAM (8GB minimum)
- Check Docker memory limits
- Try a smaller model

### Frontend can't connect to backend
- Check if backend is running: `docker-compose ps`
- Verify CORS settings in `backend/app/main.py`
- Check browser console for errors

### Document processing fails
- Ensure Tesseract OCR is installed in backend container
- Check PDF is not corrupted or encrypted
- View worker logs: `docker-compose logs -f worker`

### Disk space issues
- Run space check: `./check_space.sh`
- Clean Docker: `docker system prune -af`
- Use cleanup script: `./cleanup_build.sh`
- See **DISK_SPACE_MANAGEMENT.md** for detailed strategies

## 💾 Disk Space Management

This project includes a **hybrid disk management approach** for systems with limited disk space:

### Quick Commands
```bash
# Check disk usage
./check_space.sh

# Clean build (prevents cache accumulation)
./cleanup_build.sh

# Weekly maintenance
./weekly_cleanup.sh

# Manual cleanup
docker system prune -af
```

### Why This Matters
Docker can consume significant disk space through:
- Build cache (1-5GB)
- Unused images (2-10GB)
- Ollama models (4.7GB per model)
- Container layers

### The Hybrid Solution
Since moving Docker to a different drive may fail due to filesystem incompatibility, we use aggressive cleanup strategies:

1. **Build without cache**: `docker compose build --no-cache`
2. **Regular cleanup**: `docker system prune -af`
3. **Automated scripts**: `cleanup_build.sh`, `weekly_cleanup.sh`
4. **Monitoring**: `check_space.sh`

### Documentation
- **DISK_SPACE_MANAGEMENT.md** - Comprehensive guide
- **QUICK_REFERENCE.md** - Quick commands reference
- **cleanup_build.sh** - Interactive cleanup and build
- **check_space.sh** - Monitor disk usage
- **weekly_cleanup.sh** - Weekly maintenance

### When Disk is >90% Full
```bash
# Emergency cleanup
docker compose down
docker system prune -af --volumes
rm -rf frontend/node_modules
docker compose build --no-cache
docker compose up -d
```

## 🚀 Production Deployment

For production, update the frontend Dockerfile to use the multi-stage build with Nginx:

```dockerfile
# See frontend/Dockerfile for production build
FROM node:20-alpine as builder
# ... build steps ...

FROM nginx:stable-alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
```

Then update docker-compose.yml to use port 80 for frontend.

## 📝 API Endpoints

### Documents
- `POST /api/v1/upload` - Upload a document
- `GET /api/v1/documents` - List all documents
- `DELETE /api/v1/documents/{id}` - Delete a document

### Chat
- `WS /api/v1/ws/chat` - WebSocket chat endpoint

### Jobs
- `POST /api/v1/generate-answers` - Start answer generation
- `GET /api/v1/jobs/{id}/status` - Get job status
- `GET /api/v1/generated-documents` - List generated documents

## 🤝 Contributing

This is a demonstration project built from a comprehensive PRD. Feel free to extend it with:
- User authentication
- Document sharing
- Multiple conversation threads
- Advanced handwriting synthesis
- Multi-language support
- More LLM providers

## 📄 License

MIT License - feel free to use this project for learning and development.

## 🙏 Acknowledgments

Built with:
- [FastAPI](https://fastapi.tiangolo.com/)
- [React](https://react.dev/)
- [Ollama](https://ollama.ai/)
- [LangChain](https://langchain.com/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Framer Motion](https://www.framer.com/motion/)

---

**Note**: This application is for educational purposes. Always review and understand generated content before submission.

