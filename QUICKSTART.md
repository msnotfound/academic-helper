# 🚀 Quick Start Guide

## Step 1: Start the Application

```bash
# Option 1: Use the startup script
./start.sh

# Option 2: Manual start
docker-compose up --build
```

**First-time setup takes 5-10 minutes** to download the Ollama model (~4.7GB).

## Step 2: Access the Application

Once all services are running:

1. Open your browser to **http://localhost:5173**
2. You'll see the stunning landing page
3. Click "Get Started" to access the dashboard

## Step 3: Upload Documents (Required for both modes)

1. In the dashboard, switch to **"Generate Mode"**
2. Drag and drop PDF files or click to browse
3. Wait for the upload and processing to complete
4. You'll see a success indicator when ready

## Step 4A: Chat with Your Documents

1. Switch to **"Chat Mode"**
2. Type your question in the input box
3. Press Enter or click Send
4. Watch the AI respond in real-time with streaming text!

**Example questions:**
- "What are the main topics in this document?"
- "Explain the concept of X from my notes"
- "Summarize chapter 3"

## Step 5B: Generate Assignment Answers

1. Stay in **"Generate Mode"**
2. Select your assignment document
3. Choose a tone (academic, casual, or concise)
4. Click "Generate Answers"
5. Monitor the progress bar
6. Download the generated PDF when complete

## 📋 Checking Service Status

```bash
# View all logs
docker-compose logs -f

# Check specific service
docker-compose logs -f backend
docker-compose logs -f worker
docker-compose logs -f ollama

# Check if services are running
docker-compose ps

# Check API health
curl http://localhost:8000/health
```

## 🔧 Troubleshooting

### "Cannot connect to backend"
```bash
# Restart backend service
docker-compose restart backend

# Check backend logs
docker-compose logs -f backend
```

### "WebSocket connection failed"
- Wait for all services to fully start (check logs)
- Ensure port 8000 is not blocked by firewall
- Try refreshing the page

### "Ollama model not found"
```bash
# Enter the ollama container and pull model manually
docker-compose exec ollama ollama pull llama3.1:8b
```

### "Document processing stuck"
```bash
# Check worker logs
docker-compose logs -f worker

# Restart worker
docker-compose restart worker
```

## 🛑 Stopping the Application

```bash
# Stop all services
docker-compose down

# Stop and remove volumes (fresh start)
docker-compose down -v
```

## 💡 Pro Tips

1. **Upload documents first** - Both modes need documents to work properly
2. **Be specific** - Ask clear, detailed questions for better responses
3. **Use chat mode** - For quick Q&A about your documents
4. **Use generate mode** - For complete assignment solutions
5. **Monitor progress** - Watch the logs to see what's happening

## 🎯 Example Workflow

1. Upload your textbook chapters (5 PDFs)
2. Upload your assignment (1 PDF)
3. Use chat mode to understand concepts
4. Use generate mode to create initial answers
5. Review and customize the generated content

## 📊 Expected Performance

- **Upload**: 2-5 seconds per file
- **Processing**: 5-10 seconds per page
- **Chat response**: 1-3 seconds (streaming)
- **Answer generation**: 30-120 seconds

## 🆘 Need Help?

Check the main README.md for detailed documentation, or:

```bash
# View API documentation
open http://localhost:8000/docs

# Check service health
curl http://localhost:8000/health
```

---

**Ready to ace your exams? Let's go! 🎓✨**

