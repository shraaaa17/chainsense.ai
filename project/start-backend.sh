#!/bin/bash

echo "🚀 Starting ChainSense AI Backend..."
echo "======================================"

cd backend

if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found. Creating from template..."
    cp .env.example .env
    echo "📝 Please add your GEMINI_API_KEY to backend/.env"
fi

if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

echo "🔧 Activating virtual environment..."
source venv/bin/activate

echo "📥 Installing Python dependencies..."
pip install -q -r requirements.txt

echo "✅ Starting FastAPI server..."
python main.py
