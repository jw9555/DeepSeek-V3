#!/bin/bash
# Setup script for daily news collection cron job

# Get the absolute path to the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
NEWS_SCRIPT="$SCRIPT_DIR/news_collector.py"
LOG_FILE="$SCRIPT_DIR/news_collector.log"

# Make the Python script executable
chmod +x "$NEWS_SCRIPT"

# Create a cron job that runs daily at 9:00 AM
# The cron expression: 0 9 * * * means "at 9:00 AM every day"

echo "Setting up cron job for daily news collection..."

# Create a temporary file with the new cron job
CRON_JOB="0 9 * * * cd $SCRIPT_DIR && /usr/bin/python3 $NEWS_SCRIPT >> $LOG_FILE 2>&1"

# Check if cron job already exists
(crontab -l 2>/dev/null | grep -v "$NEWS_SCRIPT") | crontab -

# Add the new cron job
(crontab -l 2>/dev/null; echo "$CRON_JOB") | crontab -

echo "Cron job installed successfully!"
echo "The news collector will run daily at 9:00 AM"
echo "Logs will be saved to: $LOG_FILE"
echo ""
echo "Current crontab:"
crontab -l

echo ""
echo "To manually test the script, run:"
echo "  python3 $NEWS_SCRIPT"
echo ""
echo "To view logs:"
echo "  tail -f $LOG_FILE"
echo ""
echo "To remove the cron job:"
echo "  crontab -e"
echo "  (then delete the line containing news_collector.py)"
