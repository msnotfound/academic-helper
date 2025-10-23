#!/bin/bash

# Weekly Maintenance Script
# Run this every week to keep disk space under control

set -e

echo "🗓️  Weekly Maintenance - Academic Helper"
echo "======================================="
echo ""

# Check if docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Show initial state
echo "📊 Initial State:"
echo ""
df -h | grep -E '^/dev/' | head -1
echo ""
docker system df
echo ""

# Confirm
read -p "Run weekly cleanup? This will stop services temporarily. (y/N) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Cancelled."
    exit 0
fi

echo ""
echo "🧹 Step 1: Stopping services..."
docker compose down

echo ""
echo "🧹 Step 2: Removing unused Docker resources..."
docker system prune -af

echo ""
echo "🧹 Step 3: Cleaning build cache..."
docker builder prune -af

echo ""
echo "🧹 Step 4: Cleaning old data..."
read -p "Remove old uploads and generated files? (y/N) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "   Cleaning data directory..."
    find ./data/uploads -type f -mtime +30 -delete 2>/dev/null || true
    find ./data/generated -type f -mtime +30 -delete 2>/dev/null || true
    echo "   ✅ Removed files older than 30 days"
fi

echo ""
echo "🧹 Step 5: Cleaning system cache..."
if command -v apt-get &> /dev/null; then
    sudo apt-get clean 2>/dev/null || true
    sudo apt-get autoclean 2>/dev/null || true
    echo "   ✅ APT cache cleaned"
fi

echo ""
echo "📊 After Cleanup:"
echo ""
df -h | grep -E '^/dev/' | head -1
echo ""
docker system df
echo ""

echo "✅ Weekly maintenance complete!"
echo ""

# Offer to restart
read -p "Restart services now? (Y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Nn]$ ]]; then
    echo "🚀 Starting services..."
    docker compose up -d
    echo ""
    echo "✅ Services restarted!"
    echo "   Frontend: http://localhost:5173"
    echo "   Backend:  http://localhost:8000"
else
    echo "ℹ️  Start services manually with: docker compose up -d"
fi

echo ""
echo "💡 Next maintenance: Run this script again in 7 days"
echo ""

