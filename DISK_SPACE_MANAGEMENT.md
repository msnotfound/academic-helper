# 💾 Disk Space Management Guide

## The Problem

Your current drive fills up quickly due to:
1. **Docker build cache** - Can grow to several GB
2. **Unused Docker images** - Old/dangling images accumulate
3. **Container layers** - Multiple builds create layers
4. **Ollama models** - 4.7GB+ per model
5. **Frontend node_modules** - Can be 500MB+

## The Hybrid Solution

Since moving Docker to OS1 drive failed (filesystem incompatibility), we use aggressive disk cleanup while keeping Docker on the current drive.

---

## 🚀 Quick Commands

### Build WITHOUT Cache (Saves Space)
```bash
# Clean build - no cache, removes old images
docker compose build --no-cache --pull

# Or use the cleanup script
./cleanup_build.sh
```

### Regular Cleanup (Run Weekly)
```bash
# Remove all stopped containers, unused images, build cache
docker system prune -a --volumes --force

# Check space saved
docker system df
```

### Emergency Cleanup (Drive Almost Full)
```bash
# Stop all services
docker compose down

# Nuclear option - removes EVERYTHING
docker system prune -a --volumes --force

# Remove frontend node_modules (can be rebuilt)
rm -rf frontend/node_modules

# Rebuild from scratch
docker compose build --no-cache
docker compose up -d
```

---

## 📊 Monitor Disk Usage

### Check Docker Disk Usage
```bash
# Summary
docker system df

# Detailed breakdown
docker system df -v
```

### Check Your Drive Space
```bash
# Overall disk usage
df -h

# Docker directory size
sudo du -sh /var/lib/docker

# Project directory size
du -sh /media/mayamint/OS1/Users/MAYANK\ SAHU/Desktop/LinuxFiles/academic_helper

# Ollama models size
du -sh ./ollama_models
```

---

## 🔄 Automated Cleanup Scripts

### 1. Cleanup Before Build (Recommended)

Use the `cleanup_build.sh` script:
```bash
./cleanup_build.sh
```

This script:
- ✅ Stops all containers
- ✅ Removes old images
- ✅ Cleans build cache
- ✅ Rebuilds without cache
- ✅ Starts services

### 2. Scheduled Cleanup (Optional)

Add to crontab for weekly cleanup:
```bash
# Edit crontab
crontab -e

# Add this line (runs every Sunday at 2 AM)
0 2 * * 0 cd /media/mayamint/OS1/Users/MAYANK\ SAHU/Desktop/LinuxFiles/academic_helper && docker system prune -af --volumes
```

---

## 🎯 Best Practices

### Daily Development
```bash
# Start normally
docker compose up

# When done for the day
docker compose down

# Check space occasionally
docker system df
```

### Before New Features
```bash
# Clean rebuild
docker compose down
docker system prune -af
docker compose build --no-cache
docker compose up -d
```

### Weekly Maintenance
```bash
# Full cleanup (keeps only running containers)
docker compose down
docker system prune -af --volumes
docker compose up --build -d
```

### When Drive is >90% Full
```bash
# EMERGENCY: Stop and clean everything
docker compose down -v
docker system prune -af --volumes
rm -rf frontend/node_modules
docker volume prune -f

# Rebuild minimal setup
docker compose build --no-cache backend worker
docker compose up -d
```

---

## 📦 What Takes Up Space

### Current Breakdown

| Component | Size | Can Remove? | How |
|-----------|------|-------------|-----|
| Ollama model (llama3.1:8b) | ~4.7GB | ⚠️ No* | Model needed for AI |
| Docker build cache | 1-5GB | ✅ Yes | `docker builder prune -af` |
| Unused images | 2-10GB | ✅ Yes | `docker image prune -af` |
| Frontend node_modules | ~500MB | ✅ Yes** | `rm -rf frontend/node_modules` |
| Backend dependencies | ~2GB | ⚠️ No | Needed in container |
| Data (uploads/generated) | Varies | ⚠️ Maybe | `rm -rf data/uploads/*` |
| Docker volumes | Varies | ✅ Yes | `docker volume prune -f` |

\* Only remove if switching to smaller model  
\** Will be reinstalled on next `docker compose up`

---

## 🔧 Space-Saving Configurations

### Use Smaller Ollama Model

Edit `.env`:
```bash
# Instead of llama3.1:8b (4.7GB)
OLLAMA_MODEL=mistral  # 4.1GB
# or
OLLAMA_MODEL=gemma:2b  # 1.4GB (faster but less accurate)
```

Then:
```bash
docker compose down
docker compose exec ollama ollama rm llama3.1:8b  # Remove old model
docker compose up -d
```

### Multi-Stage Docker Builds (Already Implemented for Production)

The frontend Dockerfile supports multi-stage builds:
```bash
# Production build (smaller image)
docker compose -f docker-compose.prod.yml build
```

### Limit Docker Log Size

Add to docker-compose.yml for each service:
```yaml
logging:
  driver: "json-file"
  options:
    max-size: "10m"
    max-file: "3"
```

---

## 🚨 Troubleshooting

### "No space left on device"

```bash
# 1. Check what's using space
df -h
docker system df -v

# 2. Emergency cleanup
docker compose down
docker system prune -af --volumes

# 3. Remove node_modules
rm -rf frontend/node_modules

# 4. Clean system cache
sudo apt-get clean
sudo apt-get autoclean

# 5. Restart
docker compose up --build
```

### Build fails with cache errors

```bash
# Force clean build
docker compose build --no-cache --pull
```

### Images won't delete ("image is being used")

```bash
# Stop all containers first
docker compose down
docker stop $(docker ps -aq)

# Then remove
docker system prune -af
```

---

## 📈 Monitoring Setup

### Create a monitoring script

```bash
#!/bin/bash
# save as check_space.sh

echo "=== Disk Space Report ==="
echo ""
echo "Total Disk Usage:"
df -h | grep -E '^/dev/'
echo ""
echo "Docker Usage:"
docker system df
echo ""
echo "Project Size:"
du -sh /media/mayamint/OS1/Users/MAYANK\ SAHU/Desktop/LinuxFiles/academic_helper
echo ""
echo "Ollama Models:"
du -sh ./ollama_models
echo ""
echo "Data Directory:"
du -sh ./data
```

Run it:
```bash
chmod +x check_space.sh
./check_space.sh
```

---

## 🎯 Recommended Workflow

### Option 1: Conservative (Keep Everything)
```bash
# Regular start
docker compose up

# Weekly cleanup
docker system prune -f
```

### Option 2: Aggressive (Our Hybrid Approach)
```bash
# Before starting
./cleanup_build.sh

# Daily work
docker compose up
docker compose down  # when done

# Weekly
docker compose down
docker system prune -af --volumes
docker compose up --build
```

### Option 3: Minimal (Extreme Space Saving)
```bash
# Only keep what's running
docker compose up --build --force-recreate

# Clean everything else daily
docker system prune -af

# Use smaller model
OLLAMA_MODEL=gemma:2b
```

---

## 💡 Tips to Save Space

1. **Don't keep multiple builds**
   - Clean before each build: `docker compose build --no-cache`

2. **Remove unused data regularly**
   ```bash
   rm -rf data/uploads/*  # Clear old uploads
   rm -rf data/generated/*  # Clear old outputs
   ```

3. **Use `.dockerignore`** (already configured)
   - Prevents copying large files into images

4. **Limit running services**
   ```bash
   # Only start what you need
   docker compose up backend redis  # Skip frontend if testing API
   ```

5. **Regular pruning**
   ```bash
   # Add to your daily routine
   docker system prune -f
   ```

---

## 📋 Checklist

Before starting work:
- [ ] Check disk space: `df -h`
- [ ] Check Docker usage: `docker system df`
- [ ] Clean if needed: `docker system prune -f`

After finishing work:
- [ ] Stop services: `docker compose down`
- [ ] Clean if needed: `docker system prune -f`

Weekly:
- [ ] Full cleanup: `docker system prune -af --volumes`
- [ ] Clear old data: `rm -rf data/uploads/* data/generated/*`
- [ ] Check space: `./check_space.sh`

Monthly:
- [ ] Clean rebuild: `./cleanup_build.sh`
- [ ] Review and remove old models
- [ ] System cleanup: `sudo apt-get clean`

---

## 🎊 Summary

**The Hybrid Approach:**
1. Keep Docker on current drive (OS1 has filesystem issues)
2. Build without cache: `docker compose build --no-cache`
3. Regular cleanup: `docker system prune -af`
4. Use cleanup scripts for automation
5. Monitor disk usage proactively

**Key Commands:**
- **Build clean:** `./cleanup_build.sh`
- **Quick cleanup:** `docker system prune -f`
- **Full cleanup:** `docker system prune -af --volumes`
- **Check space:** `docker system df`

---

**Remember:** Aggressive cleanup is your friend when disk space is limited! 🚀

