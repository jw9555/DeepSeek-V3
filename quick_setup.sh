#!/bin/bash
# Quick Setup Script for Daily News Collector

echo "=========================================="
echo "Daily News Collector - Quick Setup"
echo "=========================================="
echo ""

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Step 1: Check Python
echo "Step 1: Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✓ Found: $PYTHON_VERSION"
else
    echo "✗ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi
echo ""

# Step 2: Install dependencies
echo "Step 2: Installing Python dependencies..."
if pip3 install -r requirements.txt; then
    echo "✓ Dependencies installed successfully"
else
    echo "✗ Failed to install dependencies"
    exit 1
fi
echo ""

# Step 3: Create config file
echo "Step 3: Setting up email configuration..."
if [ ! -f "email_config.json" ]; then
    echo "Creating email_config.json from template..."
    cp email_config.json.example email_config.json
    chmod 600 email_config.json
    echo "✓ Created email_config.json"
    echo ""
    echo "⚠️  IMPORTANT: You must edit email_config.json with your credentials!"
    echo "   Run: nano email_config.json"
    echo "   Or: vim email_config.json"
    echo ""
else
    echo "✓ email_config.json already exists"
fi
echo ""

# Step 4: Make scripts executable
echo "Step 4: Making scripts executable..."
chmod +x news_collector.py
chmod +x news_collector_enhanced.py
chmod +x setup_cron.sh
echo "✓ Scripts are now executable"
echo ""

# Step 5: Test the script
echo "Step 5: Would you like to test the news collector now? (y/n)"
read -r response
if [[ "$response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
    echo ""
    echo "Running test..."
    echo "=========================================="
    python3 news_collector_enhanced.py
    echo "=========================================="
    echo ""
fi

# Step 6: Setup cron job
echo "Step 6: Would you like to set up the daily cron job now? (y/n)"
read -r response
if [[ "$response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
    echo ""
    ./setup_cron.sh
    echo ""
fi

echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next Steps:"
echo "1. Edit email_config.json with your email credentials"
echo "   nano email_config.json"
echo ""
echo "2. (Optional) Get a free NewsAPI key from https://newsapi.org/"
echo "   Add it to email_config.json under 'news_api_key'"
echo ""
echo "3. Test the script manually:"
echo "   python3 news_collector_enhanced.py"
echo ""
echo "4. Set up the daily cron job:"
echo "   ./setup_cron.sh"
echo ""
echo "5. View logs:"
echo "   tail -f news_collector.log"
echo ""
echo "For detailed instructions, see: NEWS_COLLECTOR_README.md"
echo ""
