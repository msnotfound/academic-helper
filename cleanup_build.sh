#!/bin/bash

# Cleanup Build Script - Hybrid Disk Space Management
# This script rebuilds the project while aggressively managing disk space

set -e

echo "🧹 Disk Space Management - Clean Build"
echo "======================================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to show disk usage
show_space() {
    echo ""
    echo "📊 Current Disk Usage:"
    df -h | grep -E '^/dev/' | awk '{print "   "$1": "$3"/"$2" ("$5" used)"}'
    echo ""
    echo "🐳 Docker Disk Usage:"
    docker system df | tail -n +2 | while read line; do
        echo "   $line"
    done
    echo ""
}

# Function to cleanup
cleanup() {
    echo "${YELLOW}🗑️  Cleaning up Docker...${NC}"
    
    # Stop all containers
    echo "   Stopping containers..."
    docker compose down 2>/dev/null || true
    
    # Remove dangling images
    echo "   Removing dangling images..."
    docker image prune -f
    
    # Remove build cache
    echo "   Removing build cache..."
    docker builder prune -af
    
    # Remove stopped containers
    echo "   Removing stopped containers..."
    docker container prune -f
    
    # Remove unused volumes (careful!)
    read -p "   Remove unused volumes? (y/N) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        docker volume prune -f
    fi
    
    echo "${GREEN}✅ Cleanup complete!${NC}"
}

# Show initial space
echo "📍 Before Cleanup:"
show_space

# Ask for cleanup level
echo "Choose cleanup level:"
echo "  1) Light    - Remove dangling images and build cache"
echo "  2) Medium   - Light + stopped containers"
echo "  3) Heavy    - Medium + unused volumes"
echo "  4) Nuclear  - Everything including all unused images"
echo "  5) Skip     - Just rebuild without cleanup"
echo ""
read -p "Enter choice (1-5): " -n 1 -r
echo ""
echo ""

case $REPLY in
    1)
        echo "${YELLOW}🧹 Light cleanup...${NC}"
        docker image prune -f
        docker builder prune -af
        ;;
    2)
        echo "${YELLOW}🧹 Medium cleanup...${NC}"
        docker compose down
        docker image prune -f
        docker builder prune -af
        docker container prune -f
        ;;
    3)
        echo "${YELLOW}🧹 Heavy cleanup...${NC}"
        docker compose down
        docker system prune -f
        docker builder prune -af
        ;;
    4)
        echo "${RED}☢️  Nuclear cleanup...${NC}"
        docker compose down
        docker system prune -af --volumes
        ;;
    5)
        echo "${GREEN}⏭️  Skipping cleanup${NC}"
        ;;
    *)
        echo "${YELLOW}Invalid choice, using medium cleanup${NC}"
        docker compose down
        docker image prune -f
        docker builder prune -af
        docker container prune -f
        ;;
esac

# Show space after cleanup
echo ""
echo "📍 After Cleanup:"
show_space

# Build without cache
echo "${YELLOW}🏗️  Building containers (without cache)...${NC}"
echo ""

read -p "Build without cache? This ensures a clean build. (Y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Nn]$ ]]; then
    echo "Building with --no-cache --pull..."
    docker compose build --no-cache --pull
else
    echo "Building normally..."
    docker compose build
fi

# Show space after build
echo ""
echo "📍 After Build:"
show_space

# Start services
echo ""
read -p "Start services now? (Y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Nn]$ ]]; then
    echo "${GREEN}🚀 Starting services...${NC}"
    docker compose up -d
    
    echo ""
    echo "✅ Services started!"
    echo ""
    echo "📍 Access points:"
    echo "   Frontend:  http://localhost:5173"
    echo "   Backend:   http://localhost:8000"
    echo "   API Docs:  http://localhost:8000/docs"
    echo ""
    echo "📝 View logs:"
    echo "   docker compose logs -f"
    echo ""
    
    # Wait and show logs
    sleep 2
    read -p "Show logs? (Y/n) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Nn]$ ]]; then
        docker compose logs -f
    fi
else
    echo "${YELLOW}ℹ️  Services not started. Start manually with:${NC}"
    echo "   docker compose up -d"
fi

echo ""
echo "${GREEN}✅ Done!${NC}"
echo ""

# Final space check
echo "📍 Final Disk Usage:"
show_space

# Recommendations
echo "💡 Tips:"
echo "   • Run 'docker system prune -f' regularly"
echo "   • Monitor space: docker system df"
echo "   • Check drive: df -h"
echo "   • See DISK_SPACE_MANAGEMENT.md for more tips"
echo ""

