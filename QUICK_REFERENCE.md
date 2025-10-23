# 🚀 Quick Reference - Disk Space Management

## The Hybrid Approach Problem & Solution

**Problem:** 
- Current drive filling up fast with Docker data
- Tried moving Docker to OS1 drive → Failed (filesystem incompatibility)

**Solution:** 
- Keep Docker on current drive
- Aggressively manage disk space with cleanup strategies
- Build without cache to prevent accumulation

---

## 📋 Daily Commands

### Start Your Day
```bash
# Check space first
./check_space.sh

# If space is low, clean before starting
docker system prune -f

# Start normally
docker compose up
```

### End Your Day
```bash
# Stop services (saves space)
docker compose down

# Optional: quick cleanup
docker system prune -f
```

---

## 🧹 Cleanup Commands

### Light Cleanup (Safe, run daily)
```bash
docker system prune -f
```
Removes: Stopped containers, dangling images

### Medium Cleanup (Run weekly)
```bash
docker compose down
docker system prune -af
```
Removes: All unused images, containers, build cache

### Heavy Cleanup (When space is tight)
```bash
./cleanup_build.sh
# Choose option 3: Heavy
```
Removes: Everything except running containers and volumes

### Nuclear Cleanup (Emergency: >90% disk full)
```bash
docker compose down
docker system prune -af --volumes
rm -rf frontend/node_modules
docker compose build --no-cache
docker compose up -d
```
Removes: EVERYTHING - complete clean slate

---

## 🔍 Monitoring

### Check Disk Space
```bash
# Quick check
./check_space.sh

# Manual check
df -h                    # System disk
docker system df         # Docker disk usage
docker system df -v      # Detailed Docker breakdown
```

### Find What's Using Space
```bash
# Docker components
docker system df -v

# Project directory
du -sh .
du -sh ./ollama_models
du -sh ./data
du -sh ./frontend/node_modules

# System-wide Docker
sudo du -sh /var/lib/docker
```

---

## 🏗️ Building

### Normal Build
```bash
docker compose build
```

### Clean Build (Recommended for space management)
```bash
docker compose build --no-cache --pull
```

### Automated Clean Build
```bash
./cleanup_build.sh
# Interactive menu with cleanup options
```

---

## 🎯 When to Use What

### Disk <50% Full
```bash
# Work normally
docker compose up
docker compose down
```

### Disk 50-75% Full
```bash
# Weekly cleanup
docker system prune -f
```

### Disk 75-90% Full
```bash
# Weekly cleanup + clean builds
docker system prune -af
docker compose build --no-cache
```

### Disk >90% Full
```bash
# Emergency cleanup
./cleanup_build.sh  # Option 4: Nuclear
# or
docker system prune -af --volumes
```

---

## 💾 Space-Saving Tips

### 1. Remove Old Data
```bash
# Clear uploads
rm -rf data/uploads/*

# Clear generated files  
rm -rf data/generated/*
```

### 2. Use Smaller Model
Edit `.env`:
```bash
OLLAMA_MODEL=gemma:2b  # 1.4GB instead of 4.7GB
```

### 3. Remove Frontend Cache
```bash
rm -rf frontend/node_modules
# Will reinstall on next docker compose up
```

### 4. Limit Docker Logs
Already configured in docker-compose.yml with log rotation

### 5. Remove Unused Models
```bash
docker compose exec ollama ollama list
docker compose exec ollama ollama rm <model-name>
```

---

## 🚨 Emergency Procedures

### "No space left on device"
```bash
# 1. Stop everything
docker compose down

# 2. Emergency cleanup
docker system prune -af --volumes
sudo apt-get clean
rm -rf frontend/node_modules

# 3. Restart
docker compose up --build
```

### Build Fails
```bash
# Clean and retry
docker compose build --no-cache --pull
```

### Can't Remove Images
```bash
# Stop all containers first
docker compose down
docker stop $(docker ps -aq)

# Force remove
docker system prune -af
```

---

## 📊 Size Reference

| Component | Size | Removable? |
|-----------|------|-----------|
| llama3.1:8b model | 4.7GB | Use smaller model |
| mistral model | 4.1GB | Alternative |
| gemma:2b model | 1.4GB | Smaller alternative |
| Docker build cache | 1-5GB | Yes - prune regularly |
| Unused images | 2-10GB | Yes - prune regularly |
| node_modules | ~500MB | Yes - rebuilds automatically |
| Data directory | Varies | Maybe - user data |

---

## 🔄 Recommended Workflows

### Conservative (Keep most things)
```bash
# Daily
docker compose up
docker compose down

# Weekly
docker system prune -f
```

### Balanced (Recommended - Our Hybrid Approach)
```bash
# Before starting work
./check_space.sh

# If space >75%
./cleanup_build.sh  # Option 2-3

# Daily work
docker compose up
docker compose down

# Weekly
docker system prune -af
```

### Aggressive (Minimal disk usage)
```bash
# Always build clean
docker compose down
docker system prune -af
docker compose build --no-cache
docker compose up -d

# Daily cleanup
docker system prune -f
```

---

## 📁 Files Created for Disk Management

1. **DISK_SPACE_MANAGEMENT.md** - Complete guide
2. **cleanup_build.sh** - Interactive cleanup + build script
3. **check_space.sh** - Quick space monitoring
4. **QUICK_REFERENCE.md** - This file

---

## ⚡ One-Liners

```bash
# Quick space check
df -h && docker system df

# Fast cleanup
docker system prune -f

# Deep cleanup
docker system prune -af

# Nuclear option
docker system prune -af --volumes

# Clean build
docker compose build --no-cache --pull

# Check what's running
docker compose ps

# View logs
docker compose logs -f

# Restart everything fresh
docker compose down && docker compose up --build -d
```

---

## 🎯 TL;DR

**The Hybrid Solution:**
1. Docker stays on current drive (OS1 incompatible)
2. Use `./cleanup_build.sh` for clean builds
3. Use `./check_space.sh` to monitor
4. Run `docker system prune -f` regularly
5. Build with `--no-cache` when space is tight

**Most Important Commands:**
- Check: `./check_space.sh`
- Clean: `docker system prune -af`
- Build: `./cleanup_build.sh`

---

**Remember:** When in doubt, run `./check_space.sh` first! 🚀

