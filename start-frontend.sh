#!/bin/bash
# Startup script for Helios-Watch Frontend

echo "🎨 Starting Helios-Watch Frontend..."
echo ""

# Check if node_modules exists
if [ ! -d "frontend/node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
fi

# Start frontend
echo "🚀 Starting Vite dev server..."
echo "   Frontend will be available at: http://localhost:3000"
echo "   Make sure the backend is running on http://localhost:8000"
echo ""
cd frontend
npm run dev

