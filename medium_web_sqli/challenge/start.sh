#!/bin/bash

# SQL Injection Challenge Startup Script

echo "🚀 Starting SQL Injection Challenge"
echo "=================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies if needed
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Start the application
echo "🌐 Starting Flask application on port 8080..."
echo "   Access the challenge at: http://localhost:8080"
echo "   Press Ctrl+C to stop the server"
echo ""

python app.py

