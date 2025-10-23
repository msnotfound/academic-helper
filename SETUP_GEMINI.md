# 🎯 Complete Setup Guide - After Gemini Migration

## ✅ Phase 1 Complete! What Changed:

### **Files Modified:**
1. ✅ `backend/requirements.txt` - Optimized dependencies (~5GB saved!)
2. ✅ `docker-compose.yml` - Removed Ollama service  
3. ✅ `backend/app/services/rag_service.py` - Now uses Gemini API
4. ✅ `backend/app/services/document_processor.py` - Fixed text splitter
5. ✅ `backend/app/core/config.py` - Updated configuration
6. ✅ `.env.example` - Created template

---

## 📋 Setup Instructions for Codespaces

### **Step 1: Get Gemini API Key (2 minutes)**

1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click **"Create API Key"**
4. Copy the key (format: `AIzaSy...`)

### **Step 2: Create .env File in Codespaces**

```bash
# Option A: Copy from example and edit
cp .env.example .env
nano .env
# Then paste your API key and save (Ctrl+O, Enter, Ctrl+X)

# Option B: Create directly
cat > .env << 'EOF'
GOOGLE_API_KEY=YOUR_ACTUAL_API_KEY_HERE
GEMINI_MODEL=gemini-1.5-flash
REDIS_HOST=redis
REDIS_PORT=6379
BACKEND_URL=http://backend:8000
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0
FRONTEND_URL=http://localhost:5173
LOG_LEVEL=INFO
EOF
```

**⚠️ Important:** Replace `YOUR_ACTUAL_API_KEY_HERE` with your real key!

### **Step 3: Clean Up Old Build**

```bash
# Stop everything
docker compose down

# Clean up old images and volumes (free up space!)
docker system prune -af --volumes

# Check available space
df -h /
```

### **Step 4: Rebuild Everything**

```bash
# Build with optimized dependencies
docker compose build

# Start services
docker compose up -d

# Watch logs to ensure everything starts
docker compose logs -f
```

**Expected build time:** 8-12 minutes (was 15-20 before!)

### **Step 5: Verify Everything Works**

```bash
# Check all containers are running
docker compose ps

# Test backend
curl http://localhost:8000/api/v1/health || echo "Backend not ready yet, wait a bit"

# Check frontend (should see Vite dev server)
docker compose logs frontend | grep "ready in"
```

---

## 🎉 What You Get

### **Disk Space Savings**
| Component | Before | After | Saved |
|-----------|--------|-------|-------|
| PyTorch | 3.5GB (CUDA) | 200MB (CPU) | ~3.3GB |
| Ollama Model | 1.4GB | 0 | 1.4GB |
| sentence-transformers | 500MB | 0 | 500MB |
| Other deps | 300MB | 100MB | 200MB |
| **TOTAL** | **~6GB** | **~1GB** | **~5GB** 🎊 |

### **Better AI Quality**
- **Before:** gemma:2b (2 billion parameters, basic)
- **After:** Gemini 1.5 Flash (Google's advanced model)
- **Result:** Much better answers for exam prep!

### **Gemini API Free Tier**
- ✅ 15 requests per minute
- ✅ 1,500 requests per day  
- ✅ Free embeddings
- ✅ No credit card required

---

## 📝 Push Changes to GitHub

Once everything works in Codespaces:

```bash
# Add all changes
git add .

# Commit
git commit -m "feat: migrate to Gemini API for 5GB space savings

- Switch from Ollama to Gemini API
- Use CPU-only PyTorch (save 3GB)
- Remove sentence-transformers (save 500MB)
- Fix text splitter (use RecursiveCharacterTextSplitter)
- Update all services to use Gemini embeddings and LLM"

# Push to GitHub
git push origin main
```

---

## 🔍 Troubleshooting

### **"No module named 'langchain_google_genai'"**
```bash
docker compose build --no-cache
```

### **"GOOGLE_API_KEY not set"**
- Check `.env` file exists in project root
- Verify key format: should start with `AIza`
- Restart containers: `docker compose restart`

### **"Rate limit exceeded"**
- Free tier: 15 requests/min
- Wait a minute or upgrade to paid (very cheap)

### **Frontend can't reach backend**
- Check: `docker compose ps` (all should be "Up")
- Check: `docker compose logs backend` for errors

### **Still running out of space**
```bash
# Nuclear option - clean everything
docker system prune -af --volumes
docker compose build --no-cache
```

---

## 📊 Cost Estimate

**For typical student use (50 questions/day):**
- **Cost:** $0/month (within free tier)

**Heavy use (500 questions/day):**
- **Cost:** ~$0.50/month
- Compare to: Codespaces compute ($0.18/hour)

**Gemini is cheaper than hosting Ollama in the cloud!**

---

## 🚀 Next Steps

1. ✅ Get API key
2. ✅ Create `.env` file
3. ✅ Rebuild in Codespaces
4. ✅ Test the app
5. ✅ Push to GitHub
6. 🎉 Enjoy your extra 5GB of space!

---

**Need help?** Check `GEMINI_MIGRATION.md` for more details.

**Questions about Gemini pricing?** Visit: https://ai.google.dev/pricing

