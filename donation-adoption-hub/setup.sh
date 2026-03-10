#!/bin/bash

# Hope & Home Platform Setup Script

echo "=========================================="
echo "  Hope & Home Platform Setup"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3."
    exit 1
fi

echo "✓ pip3 found"
echo ""

# Install dependencies
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""
echo "=========================================="
echo "  Setup Complete!"
echo "=========================================="
echo ""
echo "📋 Next Steps:"
echo ""
echo "1. Update MongoDB URI in backend/config/config.py"
echo "   - Get your MongoDB Atlas connection string"
echo "   - Replace the MONGO_URI value"
echo ""
echo "2. Start the application:"
echo "   python3 backend/app.py"
echo ""
echo "3. Access the application:"
echo "   http://localhost:5000"
echo ""
echo "=========================================="
