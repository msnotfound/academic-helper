#!/bin/bash

# Quick Disk Space Check Script

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "==================================="
echo "💾 Disk Space Report"
echo "==================================="
echo ""

# System disk usage
echo "📊 System Disk Usage:"
df -h | grep -E '^/dev/' | while IFS= read -r line; do
    usage=$(echo "$line" | awk '{print $5}' | sed 's/%//')
    if [ "$usage" -gt 90 ]; then
        echo -e "${RED}⚠️  $line${NC}"
    elif [ "$usage" -gt 75 ]; then
        echo -e "${YELLOW}⚠️  $line${NC}"
    else
        echo -e "${GREEN}✅  $line${NC}"
    fi
done
echo ""

# Docker usage
echo "🐳 Docker Disk Usage:"
docker system df 2>/dev/null || echo "Docker not running or not accessible"
echo ""

# Project directory
echo "📁 Project Directory:"
PROJECT_DIR="/media/mayamint/OS1/Users/MAYANK SAHU/Desktop/LinuxFiles/academic_helper"
if [ -d "$PROJECT_DIR" ]; then
    echo "   Total: $(du -sh "$PROJECT_DIR" 2>/dev/null | awk '{print $1}')"
    
    if [ -d "$PROJECT_DIR/ollama_models" ]; then
        echo "   Ollama Models: $(du -sh "$PROJECT_DIR/ollama_models" 2>/dev/null | awk '{print $1}')"
    fi
    
    if [ -d "$PROJECT_DIR/data" ]; then
        echo "   Data: $(du -sh "$PROJECT_DIR/data" 2>/dev/null | awk '{print $1}')"
    fi
    
    if [ -d "$PROJECT_DIR/frontend/node_modules" ]; then
        echo "   Node Modules: $(du -sh "$PROJECT_DIR/frontend/node_modules" 2>/dev/null | awk '{print $1}')"
    fi
fi
echo ""

# Recommendations
echo "💡 Recommendations:"
echo ""

# Check if cleanup needed
DISK_USAGE=$(df -h | grep -E '^/dev/' | head -1 | awk '{print $5}' | sed 's/%//')
if [ "$DISK_USAGE" -gt 90 ]; then
    echo -e "${RED}⚠️  CRITICAL: Disk usage >90%!${NC}"
    echo "   Run: ./cleanup_build.sh (option 4: Nuclear)"
    echo "   Or: docker system prune -af --volumes"
elif [ "$DISK_USAGE" -gt 75 ]; then
    echo -e "${YELLOW}⚠️  WARNING: Disk usage >75%${NC}"
    echo "   Run: ./cleanup_build.sh (option 3: Heavy)"
    echo "   Or: docker system prune -af"
else
    echo -e "${GREEN}✅ Disk space healthy${NC}"
    echo "   Regular cleanup: docker system prune -f"
fi

echo ""

# Docker build cache check
BUILD_CACHE=$(docker system df 2>/dev/null | grep "Build Cache" | awk '{print $4}' | sed 's/GB//')
if [ ! -z "$BUILD_CACHE" ] && [ $(echo "$BUILD_CACHE > 2" | bc -l) -eq 1 ]; then
    echo "   Docker build cache is large (${BUILD_CACHE}GB)"
    echo "   Clean it: docker builder prune -af"
    echo ""
fi

# Quick cleanup commands
echo "🧹 Quick Cleanup Commands:"
echo "   Light:   docker system prune -f"
echo "   Heavy:   docker system prune -af"
echo "   Nuclear: docker system prune -af --volumes"
echo "   Script:  ./cleanup_build.sh"
echo ""

echo "==================================="

