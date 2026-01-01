#!/bin/bash

echo "🚀 Setting up XTTS-v2 Voice Cloning Environment"
echo "================================================"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✓ Python3 found: $(python3 --version)"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "📋 Next steps:"
    echo "  1. To use Jupyter notebook: jupyter notebook tts.ipynb"
    echo "  2. To use Python script: python3 run_tts.py --text 'Your text here'"
    echo ""
    echo "💡 Example:"
    echo "  python3 run_tts.py --text 'Hello, this is a test' --speaker ./voice-2.mp3"
    echo ""
else
    echo ""
    echo "❌ Installation failed. Please check the error messages above."
    exit 1
fi

