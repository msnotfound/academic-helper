# 🛠️ Disk Space Management Tools - Visual Guide

## 📊 Your Disk Space Toolkit

```
┌─────────────────────────────────────────────────────────────┐
│                  DISK SPACE MANAGEMENT                      │
│                    (Hybrid Approach)                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│  MONITORING     │  │   CLEANUP       │  │  MAINTENANCE    │
├─────────────────┤  ├─────────────────┤  ├─────────────────┤
│                 │  │                 │  │                 │
│ check_space.sh  │  │cleanup_build.sh │  │weekly_cleanup.sh│
│                 │  │                 │  │                 │
│ • Quick check   │  │ • Interactive   │  │ • Full cleanup  │
│ • Color warnings│  │ • 5 levels      │  │ • Restarts      │
│ • Recommendations│  │ • Auto build   │  │ • Automated     │
│                 │  │                 │  │                 │
└─────────────────┘  └─────────────────┘  └─────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                      DOCUMENTATION                           │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  📘 DISK_SPACE_MANAGEMENT.md  - Complete guide (7.9K)       │
│  📗 QUICK_REFERENCE.md        - Quick commands (5.8K)       │
│  📙 HYBRID_APPROACH_SUMMARY.md - This solution (9.5K)       │
│  📕 README.md                 - Updated with disk mgmt      │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

---

## 🎯 Which Tool When?

### Daily Use

```
Morning:
┌──────────────────────────┐
│ ./check_space.sh         │  ← Check before starting
└──────────────────────────┘
           ↓
    Space OK? (< 75%)
           ↓
┌──────────────────────────┐
│ docker compose up        │  ← Start normally
└──────────────────────────┘

Evening:
┌──────────────────────────┐
│ docker compose down      │  ← Stop to save space
└──────────────────────────┘
```

### Space Issues

```
Disk 75-90% Full:
┌──────────────────────────┐
│ ./cleanup_build.sh       │  ← Interactive cleanup
│ Choose: 3 (Heavy)        │
└──────────────────────────┘

Disk > 90% Full:
┌──────────────────────────┐
│ docker compose down      │
│ docker system prune -af  │  ← Nuclear cleanup
│ --volumes                │
└──────────────────────────┘
```

### Weekly Routine

```
Saturday Morning:
┌──────────────────────────┐
│ ./weekly_cleanup.sh      │  ← Automated maintenance
└──────────────────────────┘
```

---

## 📖 Tool Details

### 1️⃣ check_space.sh (2.8K)

**Purpose:** Quick health check

**Shows:**
- ✅ System disk usage (color-coded)
- 🐳 Docker space breakdown
- 📁 Project directory sizes
- 💡 Smart recommendations

**Usage:**
```bash
./check_space.sh
```

**Output Example:**
```
===================================
💾 Disk Space Report
===================================

📊 System Disk Usage:
✅  /dev/nvme0n1p4   47G   33G   12G  74% /
⚠️  /dev/nvme0n1p3  380G  322G   59G  85% /media/mayamint/OS1

🐳 Docker Disk Usage:
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          3         2         8.5GB     3.2GB
Build Cache     0         0         2.1GB     2.1GB

💡 Recommendations:
⚠️  WARNING: Disk usage >75%
   Run: ./cleanup_build.sh (option 3: Heavy)
```

**When to Use:**
- ⏰ Every morning before starting work
- 🔍 When system feels slow
- ⚠️ Before building new features
- 📊 To check what's using space

---

### 2️⃣ cleanup_build.sh (4.4K)

**Purpose:** Interactive cleanup + build

**Features:**
- 🎛️ 5 cleanup levels
- 📊 Before/after space comparison
- ⚙️ No-cache build option
- 🚀 Auto-start services
- 📝 Optional log viewing

**Cleanup Levels:**
```
1. Light   → Dangling images + build cache
2. Medium  → Light + stopped containers
3. Heavy   → Medium + unused volumes
4. Nuclear → Everything unused
5. Skip    → Just rebuild
```

**Usage:**
```bash
./cleanup_build.sh

# Interactive prompts:
# 1. Choose cleanup level
# 2. Confirm no-cache build
# 3. Start services?
# 4. View logs?
```

**When to Use:**
- 🏗️ Before major development work
- 🧹 When space is 75%+ full
- 🔄 Weekly deep clean
- 🐛 When builds are failing

**What it Does:**
```
1. Shows current disk usage
2. Runs selected cleanup level
3. Shows space saved
4. Builds without cache
5. Shows final disk usage
6. Optionally starts services
```

---

### 3️⃣ weekly_cleanup.sh (2.1K)

**Purpose:** Automated weekly maintenance

**Features:**
- 🛑 Stops all services
- 🗑️ Removes unused resources
- 🧹 Cleans build cache
- 📅 Removes old files (>30 days)
- 🔄 Restarts services
- 📊 Before/after comparison

**Usage:**
```bash
./weekly_cleanup.sh

# Prompts:
# 1. Confirm cleanup
# 2. Remove old data files?
# 3. Restart services?
```

**What it Cleans:**
- Docker containers (stopped)
- Docker images (unused)
- Docker build cache
- Data files >30 days old
- APT cache (system)

**When to Use:**
- 📆 Every Saturday/Sunday
- 🔄 After finishing a project phase
- 🧹 Monthly deep clean
- 📦 Before backing up

**Typical Results:**
```
Before: 45GB / 50GB (90%)
After:  35GB / 50GB (70%)
Space Saved: 10GB
```

---

## 📚 Documentation Guide

### For Daily Tasks → `QUICK_REFERENCE.md`
Quick commands you need daily:
- Start/stop commands
- Cleanup commands
- Monitoring commands
- Emergency procedures

### For Deep Dive → `DISK_SPACE_MANAGEMENT.md`
Complete guide covering:
- Why Docker uses space
- All cleanup strategies
- Monitoring setup
- Best practices
- Troubleshooting
- Advanced techniques

### For Understanding → `HYBRID_APPROACH_SUMMARY.md`
The story behind this solution:
- The original problem
- Why OS1 drive failed
- How hybrid approach works
- All tools explained
- Best practices

---

## 🎮 Command Cheat Sheet

### Quick Actions
```bash
# Check space
./check_space.sh

# Light cleanup (safe)
docker system prune -f

# Medium cleanup
docker system prune -af

# Heavy cleanup (interactive)
./cleanup_build.sh

# Weekly maintenance
./weekly_cleanup.sh

# Emergency (>90% full)
docker compose down
docker system prune -af --volumes
```

### Monitoring
```bash
# System disk
df -h

# Docker breakdown
docker system df
docker system df -v

# Project size
du -sh .
du -sh ./ollama_models
du -sh ./data
```

### Building
```bash
# Normal
docker compose build

# Clean build
docker compose build --no-cache

# With cleanup
./cleanup_build.sh
```

---

## 🎯 Workflow Examples

### Example 1: Starting Fresh Project
```bash
# 1. Check space
./check_space.sh

# 2. Clean build if needed
./cleanup_build.sh  # Option 3: Heavy

# 3. Work normally
docker compose up
```

### Example 2: Weekly Routine
```bash
# Saturday morning
./weekly_cleanup.sh

# Answers prompts:
# - Run cleanup? Y
# - Remove old files? Y
# - Restart services? Y
```

### Example 3: Emergency (Disk Full)
```bash
# 1. Stop everything
docker compose down

# 2. Nuclear cleanup
docker system prune -af --volumes

# 3. Remove optional files
rm -rf frontend/node_modules

# 4. Clean rebuild
docker compose build --no-cache

# 5. Start fresh
docker compose up -d
```

### Example 4: Before Deployment
```bash
# 1. Clean everything
./cleanup_build.sh  # Option 4: Nuclear

# 2. Build production images
docker compose -f docker-compose.prod.yml build --no-cache

# 3. Test
docker compose up -d

# 4. Check space
./check_space.sh
```

---

## 🔔 Alerts & Warnings

### Color Codes (check_space.sh)

- 🟢 **Green** (<75% full) - Healthy, normal operation
- 🟡 **Yellow** (75-90% full) - Warning, cleanup recommended
- 🔴 **Red** (>90% full) - Critical, immediate action needed

### Recommended Actions

| Disk Usage | Action | Tool |
|------------|--------|------|
| < 50% | None needed | Continue working |
| 50-75% | Light cleanup | `docker system prune -f` |
| 75-85% | Medium cleanup | `./cleanup_build.sh` (option 2) |
| 85-90% | Heavy cleanup | `./cleanup_build.sh` (option 3) |
| > 90% | Emergency | `docker system prune -af --volumes` |

---

## 💡 Pro Tips

### 1. Make it a Habit
```bash
# Add to your .bashrc or .zshrc
alias dspace='cd /path/to/academic_helper && ./check_space.sh'
alias dclean='cd /path/to/academic_helper && docker system prune -f'
```

### 2. Schedule Weekly Cleanup
```bash
# Add to crontab
crontab -e

# Run every Sunday at 2 AM
0 2 * * 0 cd /path/to/academic_helper && ./weekly_cleanup.sh
```

### 3. Monitor Regularly
```bash
# Quick check
watch -n 60 df -h  # Every minute

# Or use the script
watch -n 300 ./check_space.sh  # Every 5 minutes
```

### 4. Keep Data Manageable
```bash
# Regularly archive old uploads
tar -czf archive_$(date +%Y%m%d).tar.gz data/uploads/*
rm -rf data/uploads/*

# Move to OS1 drive for storage
mv archive_*.tar.gz /media/mayamint/OS1/backups/
```

---

## 🎊 Summary

You now have a complete toolkit:

**✅ 3 Scripts**
- `check_space.sh` - Monitor
- `cleanup_build.sh` - Clean & build
- `weekly_cleanup.sh` - Maintain

**✅ 4 Guides**
- `DISK_SPACE_MANAGEMENT.md` - Complete reference
- `QUICK_REFERENCE.md` - Quick commands
- `HYBRID_APPROACH_SUMMARY.md` - Solution story
- `DISK_SPACE_TOOLS.md` - This visual guide

**✅ Updated README**
- Disk management section
- Links to all docs
- Emergency procedures

**✅ Hybrid Approach**
- Docker stays on current drive
- Aggressive cleanup prevents buildup
- Automated monitoring and maintenance
- Well-documented for all scenarios

---

## 🚀 Get Started

```bash
# 1. Check current state
./check_space.sh

# 2. Clean if needed
./cleanup_build.sh

# 3. Work normally
docker compose up

# 4. Clean up when done
docker compose down
docker system prune -f

# 5. Weekly maintenance
./weekly_cleanup.sh
```

---

**You're all set! The hybrid approach keeps your current drive healthy! 🎉**

