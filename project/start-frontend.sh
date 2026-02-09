#!/bin/bash

echo "🚀 Starting ChainSense AI Frontend..."
echo "======================================"

if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found. Creating from template..."
    cp .env.example .env
fi

if [ ! -d "node_modules" ]; then
    echo "📦 Installing Node dependencies..."
    npm install
fi

echo "✅ Starting Vite dev server..."
npm run dev
