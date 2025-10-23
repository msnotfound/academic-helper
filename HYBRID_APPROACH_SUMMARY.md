# 🔄 Hybrid Approach - Disk Space Management

## The Problem We Solved

### Initial Issue
Your current drive was filling up fast with Docker data:
- Docker images and layers consuming GBs
- Build cache accumulating
- Ollama models taking 4.7GB+
- No space left for development

### Attempted Solution #1: Move Docker to OS1 Drive
**❌ FAILED**
- Tried to move Docker root directory to `/media/mayamint/OS1`
- Failed due to **filesystem incompatibility**
- OS1 drive has different filesystem that Docker doesn't work well with

### Final Solution: Hybrid Approach
**✅ SUCCESS**
Keep Docker on current drive BUT implement aggressive disk space management strategies.

---

## The Hybrid Solution Explained

### What "Hybrid" Means
Instead of moving Docker to another drive (impossible due to filesystem), we use a **hybrid approach** combining:

1. **Docker stays on current drive** (where it works)
2. **Aggressive cleanup** (prevents accumulation)
3. **Build without cache** (prevents bloat)
4. **Automated monitoring** (catch issues early)
5. **Regular maintenance** (keep it clean)

This is "hybrid" because we **accept the limitation** (can't move Docker) but **actively manage** the space issue.

---

## Implementation

### 1. Monitoring Tools

#### `check_space.sh` - Quick Space Check
```bash
./check_space.sh
```
- Shows system disk usage
- Shows Docker disk usage
- Shows project directory sizes
- Gives recommendations based on usage
- Color-coded warnings (green/yellow/red)

#### What it checks:
- System drives (<75% = good, >90% = critical)
- Docker images, containers, volumes, cache
- Project subdirectories (ollama_models, data, node_modules)
- Provides tailored recommendations

### 2. Cleanup Tools

#### `cleanup_build.sh` - Interactive Cleanup + Build
```bash
./cleanup_build.sh
```

**Interactive menu:**
1. **Light** - Remove dangling images and build cache
2. **Medium** - Light + stopped containers
3. **Heavy** - Medium + unused volumes
4. **Nuclear** - Everything including all unused images
5. **Skip** - Just rebuild without cleanup

**Features:**
- Shows disk space before/after each step
- Safe prompts before destructive operations
- Builds with `--no-cache` to prevent accumulation
- Option to start services after build
- Shows logs if requested

#### `weekly_cleanup.sh` - Scheduled Maintenance
```bash
./weekly_cleanup.sh
```

**What it does:**
- Stops services
- Removes unused Docker resources
- Cleans build cache
- Optionally removes old data files (>30 days)
- Cleans system APT cache
- Shows before/after disk usage
- Restarts services

---

## 3. Documentation

### `DISK_SPACE_MANAGEMENT.md`
**Complete guide including:**
- Why Docker takes space
- All cleanup commands explained
- Monitoring strategies
- Emergency procedures
- Best practices
- Automated cleanup options
- Troubleshooting guide
- Size references for all components

### `QUICK_REFERENCE.md`
**Quick command reference:**
- Daily commands
- Cleanup commands by severity
- Monitoring commands
- Building strategies
- Space-saving tips
- Emergency procedures
- One-liner commands

### Updated `README.md`
Added section:
- Disk Space Management overview
- Quick commands
- Link to detailed documentation
- Emergency procedures

---

## How to Use This System

### Daily Workflow

**Morning:**
```bash
# Check space before starting
./check_space.sh

# If space is low (>75%), quick cleanup
docker system prune -f

# Start normally
docker compose up
```

**Evening:**
```bash
# Stop to save space
docker compose down

# Optional: light cleanup
docker system prune -f
```

### Weekly Maintenance
```bash
# Run the weekly script
./weekly_cleanup.sh
```

### Before New Features / Heavy Work
```bash
# Clean build
./cleanup_build.sh
# Choose option 3 (Heavy)
```

### Emergency (Disk >90% Full)
```bash
docker compose down
docker system prune -af --volumes
rm -rf frontend/node_modules
docker compose build --no-cache
docker compose up -d
```

---

## Key Commands Reference

### Monitoring
| Command | Purpose |
|---------|---------|
| `./check_space.sh` | Quick space overview |
| `df -h` | System disk usage |
| `docker system df` | Docker space breakdown |
| `docker system df -v` | Detailed Docker breakdown |

### Cleanup (Increasing Severity)
| Command | What it removes |
|---------|----------------|
| `docker system prune -f` | Stopped containers, dangling images |
| `docker system prune -af` | All unused images, build cache |
| `docker system prune -af --volumes` | Everything + volumes |
| `./cleanup_build.sh` | Interactive with build |
| `./weekly_cleanup.sh` | Full maintenance routine |

### Building
| Command | When to use |
|---------|------------|
| `docker compose build` | Normal development |
| `docker compose build --no-cache` | Space is tight |
| `docker compose build --no-cache --pull` | Clean build, latest base images |
| `./cleanup_build.sh` | Automated clean build |

---

## What We Saved

### Before Hybrid Approach
- Docker cache grows indefinitely
- Old images accumulate
- Build cache reaches 5-10GB
- Manual cleanup only
- No monitoring
- Drive fills up unexpectedly

### After Hybrid Approach
- Automated monitoring with `check_space.sh`
- Interactive cleanup with `cleanup_build.sh`
- Weekly maintenance with `weekly_cleanup.sh`
- Build without cache option
- Color-coded warnings
- Proactive space management

### Space Savings
Depending on usage:
- **Light cleanup**: 500MB - 2GB
- **Medium cleanup**: 2GB - 5GB
- **Heavy cleanup**: 5GB - 15GB
- **Nuclear cleanup**: 10GB - 30GB+

---

## Files Created

### Scripts (Executable)
1. ✅ `cleanup_build.sh` - Interactive cleanup + build
2. ✅ `check_space.sh` - Quick space monitoring
3. ✅ `weekly_cleanup.sh` - Weekly maintenance

### Documentation
4. ✅ `DISK_SPACE_MANAGEMENT.md` - Complete guide
5. ✅ `QUICK_REFERENCE.md` - Quick commands
6. ✅ `HYBRID_APPROACH_SUMMARY.md` - This file

### Updated Files
7. ✅ `README.md` - Added disk space section

---

## Technical Details

### Why OS1 Drive Failed
- Different filesystem type (likely ext4 vs NTFS or exFAT)
- Docker requires specific filesystem features
- Symlinks/hardlinks may not work across filesystems
- Permission issues with different mount points

### Why This Approach Works
- Docker stays in native environment
- Regular cleanup prevents accumulation
- `--no-cache` builds prevent layer bloat
- Automated monitoring catches issues early
- Scheduled maintenance keeps it clean

### Build Cache Explained
When you run `docker compose build`:
1. Docker saves each build layer
2. Cache grows with each build
3. Can reach 5-10GB easily
4. `--no-cache` forces fresh build
5. Slower build but uses less space

---

## Best Practices Implemented

### ✅ Proactive Monitoring
- Run `check_space.sh` before starting work
- Color-coded warnings prevent surprises
- Automated recommendations

### ✅ Regular Cleanup
- Weekly script for maintenance
- Daily light cleanup option
- Emergency procedures documented

### ✅ Clean Builds
- `--no-cache` option available
- Interactive script makes it easy
- Prevents cache bloat

### ✅ Documentation
- Complete guide for all scenarios
- Quick reference for common tasks
- Emergency procedures

### ✅ Automation
- Scripts reduce manual work
- Consistent cleanup procedures
- Less chance of error

---

## Troubleshooting the Hybrid Approach

### "Script not found"
```bash
# Make scripts executable
chmod +x cleanup_build.sh check_space.sh weekly_cleanup.sh
```

### "Permission denied"
```bash
# Run with sudo if needed
sudo ./weekly_cleanup.sh
```

### "Docker command not found in script"
```bash
# Make sure Docker is running
sudo systemctl start docker
```

### Still running out of space
```bash
# 1. Check what's using space
./check_space.sh
docker system df -v

# 2. Nuclear cleanup
docker compose down
docker system prune -af --volumes

# 3. Remove data
rm -rf data/uploads/* data/generated/*

# 4. Consider smaller model
# Edit .env: OLLAMA_MODEL=gemma:2b
```

---

## Future Improvements

### Potential Enhancements
- [ ] Cron job for automatic weekly cleanup
- [ ] Slack/email alerts when disk >85%
- [ ] Docker BuildKit for better caching
- [ ] Remote Docker registry to offload images
- [ ] S3 backup for data directory

### Alternative Solutions Considered
1. ❌ Move Docker to OS1 (filesystem incompatible)
2. ❌ Use Docker volumes on OS1 (same issue)
3. ❌ NFS mount from OS1 (too complex)
4. ✅ **Hybrid approach** (current solution)
5. Future: Remote registry + minimal local cache

---

## Summary

### The Problem
- Current drive filling up with Docker data
- Can't move Docker due to filesystem incompatibility

### The Solution
- Hybrid approach: keep Docker on current drive
- Aggressive cleanup strategies
- Automated monitoring and maintenance
- Build without cache to prevent bloat

### The Tools
- `check_space.sh` - Monitor
- `cleanup_build.sh` - Clean and build
- `weekly_cleanup.sh` - Maintain
- Comprehensive documentation

### The Result
- ✅ Controlled disk usage
- ✅ Automated maintenance
- ✅ Proactive monitoring
- ✅ Emergency procedures
- ✅ Well-documented

---

## Quick Start

```bash
# Check current space
./check_space.sh

# If space is low
./cleanup_build.sh

# Weekly (Saturday morning)
./weekly_cleanup.sh

# Emergency
docker system prune -af --volumes
```

---

**The hybrid approach gives you the reliability of native Docker with the space efficiency of aggressive cleanup!** 🚀

---

## Questions?

Refer to:
- **DISK_SPACE_MANAGEMENT.md** - Detailed guide
- **QUICK_REFERENCE.md** - Quick commands
- **README.md** - Project overview with disk management section

**Remember:** When in doubt, run `./check_space.sh` first!

