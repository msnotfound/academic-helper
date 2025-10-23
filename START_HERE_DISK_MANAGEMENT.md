# 🎯 START HERE - Disk Space Management

## 🚀 Quick Start (30 seconds)

```bash
# 1. Check your disk space
./check_space.sh

# 2. If space is low (>75%), run cleanup
./cleanup_build.sh

# 3. Done! Now work normally
docker compose up
```

---

## 📋 What You Have

### The Problem (Solved! ✅)
- ❌ Current drive was filling up with Docker data
- ❌ Tried moving Docker to OS1 drive → Failed (filesystem incompatible)
- ✅ **Solution:** Hybrid approach - aggressive cleanup while keeping Docker on current drive

### The Solution
You now have a complete disk space management system:

**3 Scripts:**
1. 📊 `check_space.sh` - Monitor disk usage
2. 🧹 `cleanup_build.sh` - Interactive cleanup + build
3. 📅 `weekly_cleanup.sh` - Weekly maintenance

**4 Guides:**
1. 📘 `DISK_SPACE_MANAGEMENT.md` - Complete reference (7.9K)
2. 📗 `QUICK_REFERENCE.md` - Quick commands (5.8K)
3. 📙 `HYBRID_APPROACH_SUMMARY.md` - Solution explained (9.5K)
4. 📕 `DISK_SPACE_TOOLS.md` - Visual guide (12K)

---

## 🎮 Daily Commands

### Morning Routine
```bash
# Check space before starting
./check_space.sh

# If disk is >75% full
./cleanup_build.sh

# Start working
docker compose up
```

### Evening Routine
```bash
# Stop to save space
docker compose down

# Quick cleanup
docker system prune -f
```

### Weekly Maintenance
```bash
# Run on Saturday/Sunday
./weekly_cleanup.sh
```

---

## 🔍 Understanding Each Tool

### 1. check_space.sh - Your Space Monitor

**What it does:**
- Shows system disk usage with color-coded warnings
- Shows Docker space breakdown
- Shows project directory sizes
- Gives smart recommendations

**When to use:**
- ⏰ Every morning before starting
- 🔍 When system feels slow
- 📊 Before building/deploying

**Output:**
```
===================================
💾 Disk Space Report
===================================

📊 System Disk Usage:
✅  /dev/nvme0n1p4   47G   33G   12G  74% /    ← Green = Good
⚠️  /dev/nvme0n1p3  380G  322G   59G  85% /... ← Yellow = Warning

🐳 Docker Disk Usage:
Images          3     2.5GB    (1.2GB reclaimable)
Build Cache     0     2.1GB    (2.1GB reclaimable)

💡 Recommendations:
✅ Disk space healthy
   Regular cleanup: docker system prune -f
```

---

### 2. cleanup_build.sh - Interactive Cleanup

**What it does:**
- Interactive menu with 5 cleanup levels
- Shows space before/after
- Builds without cache
- Starts services

**Cleanup Levels:**
```
1. Light   → Safe daily cleanup
2. Medium  → Weekly cleanup
3. Heavy   → When space is tight
4. Nuclear → Emergency (>90% full)
5. Skip    → Just rebuild
```

**When to use:**
- 🏗️ Before major work
- 🧹 When disk is >75% full
- 🔄 Weekly deep clean

**What happens:**
```
1. Shows current space usage
2. You choose cleanup level
3. Cleans Docker resources
4. Rebuilds without cache
5. Shows space saved
6. Optionally starts services
```

---

### 3. weekly_cleanup.sh - Automated Maintenance

**What it does:**
- Full cleanup routine
- Removes old files (>30 days)
- System cache cleanup
- Restarts services

**When to use:**
- 📆 Every Saturday/Sunday
- 🔄 After project milestones
- 📦 Before backups

**What it cleans:**
- Stopped containers
- Unused images
- Build cache
- Old data files
- System APT cache

---

## 🎯 When to Use What

| Disk Usage | Status | Action | Command |
|------------|--------|--------|---------|
| < 50% | 🟢 Healthy | Work normally | - |
| 50-75% | 🟡 OK | Light cleanup | `docker system prune -f` |
| 75-85% | 🟠 Warning | Medium cleanup | `./cleanup_build.sh` (option 2) |
| 85-90% | 🟠 High | Heavy cleanup | `./cleanup_build.sh` (option 3) |
| > 90% | 🔴 Critical | Emergency | `./cleanup_build.sh` (option 4) |

---

## 📚 Documentation Guide

**New to disk space management?**
→ Start with: `DISK_SPACE_TOOLS.md` (visual guide)

**Need quick commands?**
→ Use: `QUICK_REFERENCE.md` (cheat sheet)

**Want complete guide?**
→ Read: `DISK_SPACE_MANAGEMENT.md` (everything)

**Want to understand why?**
→ Read: `HYBRID_APPROACH_SUMMARY.md` (the story)

**Just want to work?**
→ Run: `./check_space.sh` then `docker compose up`

---

## 🚨 Emergency Procedures

### Disk >90% Full - CRITICAL
```bash
# 1. Stop everything
docker compose down

# 2. Nuclear cleanup
docker system prune -af --volumes

# 3. Remove optional files
rm -rf frontend/node_modules

# 4. Clean rebuild
docker compose build --no-cache

# 5. Restart
docker compose up -d
```

### "No space left on device"
```bash
# Immediate action
docker system prune -af --volumes
sudo apt-get clean
rm -rf frontend/node_modules

# Then rebuild
./cleanup_build.sh
```

### Build fails with cache errors
```bash
# Force clean build
docker compose build --no-cache --pull
```

---

## 💡 Pro Tips

### 1. Make Aliases (Optional)
Add to `~/.bashrc` or `~/.zshrc`:
```bash
alias dspace='cd /path/to/academic_helper && ./check_space.sh'
alias dclean='cd /path/to/academic_helper && docker system prune -f'
alias dweekly='cd /path/to/academic_helper && ./weekly_cleanup.sh'
```

### 2. Schedule Weekly Cleanup (Optional)
```bash
# Edit crontab
crontab -e

# Add this line (runs every Sunday at 2 AM)
0 2 * * 0 cd /path/to/academic_helper && ./weekly_cleanup.sh
```

### 3. Check Space Regularly
```bash
# Quick one-liner
df -h | grep nvme0n1p4 && docker system df
```

### 4. Build Clean When Possible
```bash
# Instead of
docker compose build

# Use
docker compose build --no-cache  # Prevents cache bloat
```

---

## 🎓 Understanding the Hybrid Approach

### What is "Hybrid"?
We **accept** that Docker must stay on current drive (OS1 incompatible), but **actively manage** space through aggressive cleanup.

### Why OS1 Failed?
- Different filesystem (ext4 vs NTFS/exFAT)
- Docker needs specific filesystem features
- Symlinks don't work across filesystems

### Why This Works?
- Docker stays in native environment
- Regular cleanup prevents accumulation
- No-cache builds prevent bloat
- Automated monitoring catches issues early

---

## 📊 Space Breakdown

| Component | Size | Removable? | How |
|-----------|------|-----------|-----|
| Ollama model (llama3.1:8b) | 4.7GB | ⚠️ No* | Need for AI |
| Docker build cache | 1-5GB | ✅ Yes | `docker builder prune -af` |
| Unused images | 2-10GB | ✅ Yes | `docker system prune -af` |
| node_modules | ~500MB | ✅ Yes | `rm -rf frontend/node_modules` |
| Data (uploads/generated) | Varies | ⚠️ Maybe | `rm -rf data/*` |

\* Use smaller model: Edit `.env` → `OLLAMA_MODEL=gemma:2b`

---

## ✅ Verification

### Check Everything is Working
```bash
# 1. Verify scripts are executable
ls -lh *.sh

# 2. Test space check
./check_space.sh

# 3. Verify Docker is running
docker info

# 4. Check current space
df -h
```

### Expected Results
```
✅ Scripts show rwx permissions
✅ check_space.sh shows disk usage
✅ Docker info returns without errors
✅ Current drive shows <90% usage
```

---

## 🎯 Your Workflow

### Recommended Daily Workflow

**Monday - Friday:**
```bash
# Morning
./check_space.sh           # Check space
docker compose up          # Start work

# Evening
docker compose down        # Stop work
docker system prune -f     # Quick cleanup
```

**Saturday:**
```bash
./weekly_cleanup.sh        # Full maintenance
```

### When Building New Features
```bash
# Before starting
./cleanup_build.sh         # Clean build (option 2-3)

# Work on feature
docker compose up

# When done
docker compose down
docker system prune -f
```

---

## 🔧 Troubleshooting

### Scripts don't run
```bash
# Make executable
chmod +x *.sh
```

### "Permission denied" 
```bash
# Run with sudo (if needed)
sudo ./weekly_cleanup.sh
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

# 4. Use smaller model
# Edit .env: OLLAMA_MODEL=gemma:2b (1.4GB vs 4.7GB)
```

---

## 📞 Getting Help

### For Quick Help
1. Run `./check_space.sh` to see current state
2. Check `QUICK_REFERENCE.md` for commands
3. Try the cleanup script: `./cleanup_build.sh`

### For Complete Guide
1. Read `DISK_SPACE_MANAGEMENT.md` - comprehensive
2. Read `DISK_SPACE_TOOLS.md` - visual guide
3. Read `HYBRID_APPROACH_SUMMARY.md` - the story

### Common Questions

**Q: How often should I clean up?**
A: Light cleanup daily, heavy cleanup weekly

**Q: Is it safe to use "Nuclear" option?**
A: Yes, but you'll need to rebuild. Only use when >90% full

**Q: Can I automate this?**
A: Yes! Use cron to schedule `weekly_cleanup.sh`

**Q: Will I lose my data?**
A: No, unless you manually delete from `data/` directory

---

## 🎊 Summary

**You now have:**
✅ Automated disk space monitoring  
✅ Interactive cleanup tools  
✅ Weekly maintenance script  
✅ Complete documentation  
✅ Emergency procedures  
✅ Best practices guide  

**What to do now:**
1. Run `./check_space.sh` to see current state
2. If space is low, run `./cleanup_build.sh`
3. Work normally with `docker compose up`
4. Run `./weekly_cleanup.sh` every weekend

**Remember:**
- Check space before starting: `./check_space.sh`
- Clean when >75% full: `./cleanup_build.sh`
- Maintain weekly: `./weekly_cleanup.sh`

---

## 🚀 Ready to Go!

```bash
# Start now:
./check_space.sh
docker compose up

# When done:
docker compose down
docker system prune -f

# Every week:
./weekly_cleanup.sh
```

**The hybrid approach keeps your drive healthy while Docker stays where it works best! 🎉**

---

**Need more details? Check the documentation:**
- 📘 Complete Guide: `DISK_SPACE_MANAGEMENT.md`
- 📗 Quick Reference: `QUICK_REFERENCE.md`
- 📙 Solution Story: `HYBRID_APPROACH_SUMMARY.md`
- 📕 Visual Guide: `DISK_SPACE_TOOLS.md`

