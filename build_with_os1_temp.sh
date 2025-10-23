#!/bin/bash

# Build script using OS1 for temporary files
# This reduces pressure on root drive during build

echo "🏗️  Building with OS1 temporary directory..."

# Create temp directory on OS1
export TMPDIR="/media/mayamint/OS1/tmp/docker-build"
mkdir -p "$TMPDIR"

# Set Docker to use OS1 for build cache (temporary)
export DOCKER_BUILDKIT=1
export BUILDKIT_TMPDIR="$TMPDIR"

echo "📂 Using temp directory: $TMPDIR"
echo ""

# Clean up first
echo "🧹 Cleaning Docker to free space..."
docker system prune -af --volumes

echo ""
echo "🏗️  Building containers..."
docker compose build --no-cache --progress=plain

echo ""
echo "✅ Build complete!"
echo ""
echo "🚀 Start with: docker compose up -d"

