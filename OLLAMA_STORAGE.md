# 📦 Ollama Model Storage Configuration

## Current Storage Location

Ollama models are now stored in:
```
/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models/
```

This directory will contain:
- **Downloaded models** (~4.7GB for llama3.1:8b)
- **Model manifests** (metadata)
- **Model blobs** (actual model data)

## Benefits of Custom Directory

✅ **Visible storage** - You can see the files directly  
✅ **Easy backup** - Just copy the folder  
✅ **Persistent** - Survives Docker cleanup commands  
✅ **Accessible** - Can be used by other Ollama instances  
✅ **Space control** - Store on specific drive/partition  

## Directory Structure

```
/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models/
├── models/
│   ├── manifests/
│   │   └── registry.ollama.ai/
│   │       └── library/
│   │           └── llama3.1/
│   │               └── 8b
│   └── blobs/
│       └── sha256-xxxx... (4.7GB model files)
└── history/
```

## First Run

When you run `./start.sh` for the first time:

1. ✅ Ollama container starts
2. ✅ Checks `/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models/`
3. ⏳ Downloads llama3.1:8b model (~4.7GB) to this directory
4. ✅ Model is ready to use

**Progress visible at:**
```bash
# Watch the download in real-time
docker compose logs -f ollama
```

## Managing Models

### List downloaded models
```bash
docker compose exec ollama ollama list
```

### Download a different model
```bash
docker compose exec ollama ollama pull mistral
```

### Remove a model
```bash
docker compose exec ollama ollama rm llama3.1:8b
```

### Check disk usage
```bash
du -sh "/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models"
```

## Switching Models

To use a different model, update `.env`:
```bash
OLLAMA_MODEL=mistral
```

Then restart:
```bash
docker compose restart ollama worker backend
```

## Backup Strategy

### Quick backup
```bash
# Copy the entire folder
cp -r "/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models" \
     "/path/to/backup/ollama_models_backup_$(date +%Y%m%d)"
```

### Restore from backup
```bash
# Stop services
docker compose down

# Restore folder
cp -r "/path/to/backup/ollama_models_backup_YYYYMMDD" \
     "/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models"

# Start services
docker compose up -d
```

## Cleanup

If you want to free up space:

### Remove unused models
```bash
docker compose exec ollama ollama list
docker compose exec ollama ollama rm <model-name>
```

### Complete cleanup (removes all models)
```bash
# WARNING: This deletes all downloaded models!
rm -rf "/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models/"*
```

## Moving to Different Drive

If you want to move to another location later:

1. **Stop services:**
   ```bash
   docker compose down
   ```

2. **Move the folder:**
   ```bash
   mv "/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models" \
      "/new/location/ollama_models"
   ```

3. **Update docker-compose.yml:**
   ```yaml
   volumes:
     - /new/location/ollama_models:/root/.ollama
   ```

4. **Restart:**
   ```bash
   docker compose up -d
   ```

## Troubleshooting

### Permission denied
```bash
# Fix permissions
chmod -R 755 "/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models"
```

### Directory not accessible
```bash
# Verify directory exists
ls -la "/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models"

# Create if missing
mkdir -p "/media/mayamint/OS/Users/MAYANK SAHU/Desktop/ollama_models"
```

### Space issues
```bash
# Check available space
df -h "/media/mayamint/OS/Users/MAYANK SAHU/Desktop"

# Need at least 10GB free for llama3.1:8b
```

## Model Sizes Reference

| Model | Size | Free Space Needed |
|-------|------|-------------------|
| llama3.1:8b | 4.7GB | ~6GB |
| mistral | 4.1GB | ~5GB |
| llama3.1:7b | 3.8GB | ~5GB |
| gemma:2b | 1.4GB | ~2GB |
| llama3.1:70b | 40GB | ~50GB |

---

**Storage location configured!** Models will be downloaded to your Desktop folder. 📁



