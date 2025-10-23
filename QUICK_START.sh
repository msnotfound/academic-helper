#!/bin/bash
# Quick Start Script for Gemini Migration
# Run this in your GitHub Codespace after getting your API key

set -e

echo "=================================================="
echo "🚀 Academic Helper - Gemini Migration Setup"
echo "=================================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: You MUST edit .env and add your Gemini API key!"
    echo ""
    echo "Get your key from: https://makersuite.google.com/app/apikey"
    echo ""
    read -p "Press Enter after you've added your API key to .env..."
else
    echo "✅ .env file found"
fi

# Check if API key is set
if grep -q "your_gemini_api_key_here" .env; then
    echo ""
    echo "❌ ERROR: You haven't set your API key in .env yet!"
    echo ""
    echo "Edit .env file and replace 'your_gemini_api_key_here' with your actual key"
    echo "Then run this script again."
    exit 1
fi

echo ""
echo "🧹 Cleaning up old containers and images..."
docker compose down
docker system prune -af --volumes

echo ""
echo "📦 Building optimized containers (this will take 8-12 minutes)..."
docker compose build

echo ""
echo "🚀 Starting services..."
docker compose up -d

echo ""
echo "⏳ Waiting for services to be ready..."
sleep 10

echo ""
echo "✅ Checking service status..."
docker compose ps

echo ""
echo "=================================================="
echo "🎉 Setup Complete!"
echo "=================================================="
echo ""
echo "📍 Access your app:"
echo "   Frontend: Check the PORTS tab in VS Code"
echo "   Look for port 5173 and click the globe icon"
echo ""
echo "📊 Check disk space:"
echo "   df -h /"
echo ""
echo "📝 View logs:"
echo "   docker compose logs -f"
echo ""
echo "🔧 Troubleshooting:"
echo "   docker compose ps        # Check service status"
echo "   docker compose logs      # View all logs"
echo "   docker compose restart   # Restart services"
echo ""
echo "=================================================="

