#!/bin/bash

echo "🚀 Starting Exam Helper..."
echo ""
echo "This will:"
echo "  1. Build all Docker containers"
echo "  2. Start all services"
echo "  3. Download Ollama model (first time only - ~4.7GB)"
echo ""
echo "⚠️  First startup will take 5-10 minutes to download the LLM model"
echo ""

read -p "Continue? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]
then
    exit 1
fi

echo "🏗️  Building containers..."
docker compose build

echo "🎬 Starting services..."
docker compose up -d

echo ""
echo "✅ Services starting!"
echo ""
echo "📍 Access points:"
echo "   Frontend:  http://localhost:5173"
echo "   Backend:   http://localhost:8000"
echo "   API Docs:  http://localhost:8000/docs"
echo ""
echo "📝 View logs:"
echo "   All:       docker compose logs -f"
echo "   Backend:   docker compose logs -f backend"
echo "   Frontend:  docker compose logs -f frontend"
echo "   Worker:    docker compose logs -f worker"
echo "   Ollama:    docker compose logs -f ollama"
echo ""
echo "🛑 Stop services:"
echo "   docker compose down"
echo ""

# Wait a bit and show logs
sleep 3
echo "📋 Tailing logs (Ctrl+C to stop viewing)..."
docker compose logs -f

