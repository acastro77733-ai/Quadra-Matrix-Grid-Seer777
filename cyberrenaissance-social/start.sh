#!/bin/bash

# The Gilded Oracle - One-Command Deployment Script
# Usage: ./start.sh [dev|prod]

set -e

MODE=${1:-dev}

echo "🏛️  The Gilded Oracle - Deployment Script"
echo "=========================================="
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Error: Docker is not running"
    echo "Please start Docker and try again"
    exit 1
fi

# Check for .env file
if [ ! -f .env ]; then
    echo "⚠️  No .env file found. Creating from .env.example..."
    cp .env.example .env
    echo "✅ Created .env file"
    echo "⚠️  Please edit .env with your configuration before continuing"
    echo ""
    read -p "Press Enter to continue or Ctrl+C to exit and edit .env..."
fi

echo "📦 Starting services in $MODE mode..."
echo ""

if [ "$MODE" = "prod" ]; then
    echo "🚀 Production mode"
    docker-compose --profile production up -d --build
else
    echo "🔧 Development mode"
    docker-compose up -d --build
fi

echo ""
echo "⏳ Waiting for services to be healthy..."
sleep 10

# Check backend health
echo "🔍 Checking backend..."
for i in {1..30}; do
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo "✅ Backend is healthy"
        break
    fi
    if [ $i -eq 30 ]; then
        echo "❌ Backend health check failed"
        echo "Check logs: docker-compose logs backend"
        exit 1
    fi
    sleep 2
done

# Check database
echo "🔍 Checking database..."
if docker-compose exec -T db pg_isready -U oracle > /dev/null 2>&1; then
    echo "✅ Database is healthy"
else
    echo "⚠️  Database check failed (may need initialization)"
fi

echo ""
echo "✨ The Gilded Oracle is now running!"
echo "=========================================="
echo ""
echo "📚 Backend API:      http://localhost:8000"
echo "📖 API Docs:         http://localhost:8000/api/docs"
echo "🎨 Frontend:         http://localhost:5173"
echo "🗄️  Database:        localhost:5432"
echo ""
echo "📊 View logs:        docker-compose logs -f"
echo "🛑 Stop services:    docker-compose down"
echo "🔄 Restart:          docker-compose restart"
echo ""
echo "🏛️  Welcome to the Digital Renaissance!"
