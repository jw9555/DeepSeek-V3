# Daily News Collector - Setup Guide

## Overview

This automated system collects daily news about U.S. and China's politics, economy, and financial markets, and sends a comprehensive email digest every day at 9:00 AM.

## Features

- 📰 Collects news from multiple categories:
  - US Politics
  - China Politics
  - US Economy
  - China Economy
  - US Financial Markets
  - China Financial Markets
  - US-China Relations

- 📧 Sends beautifully formatted HTML email reports
- ⏰ Automated daily execution at 9:00 AM via cron job
- 🔄 Supports NewsAPI integration for real-time news
- 🎨 Professional email template with responsive design

## Files

- `news_collector_enhanced.py` - Main news collection and email script (recommended)
- `news_collector.py` - Basic version
- `setup_cron.sh` - Automated cron job setup script
- `email_config.json.example` - Configuration template
- `requirements.txt` - Python dependencies

## Setup Instructions

### Step 1: Install Dependencies

```bash
cd /vercel/sandbox
pip3 install -r requirements.txt
```

### Step 2: Configure Email Settings

1. Copy the example configuration file:
```bash
cp email_config.json.example email_config.json
```

2. Edit `email_config.json` with your email credentials:
```json
{
  "smtp_server": "smtp.163.com",
  "smtp_port": 465,
  "sender_email": "your_email@163.com",
  "sender_password": "your_password_or_app_specific_password",
  "recipient_email": "richardwu710@163.com",
  "news_api_key": "optional_newsapi_key"
}
```

**Important Notes for 163.com Email:**
- You may need to use an "App-Specific Password" instead of your regular password
- Enable SMTP service in your 163.com email settings
- Go to: Settings → POP3/SMTP/IMAP → Enable SMTP service
- Generate an authorization code to use as the password

### Step 3: (Optional) Get NewsAPI Key

For real-time news collection:

1. Visit [https://newsapi.org/](https://newsapi.org/)
2. Sign up for a free account
3. Get your API key
4. Add it to `email_config.json` under `news_api_key`

**Note:** Without a NewsAPI key, the system will use mock data for demonstration.

### Step 4: Test the Script

Run the script manually to test:

```bash
python3 news_collector_enhanced.py
```

You should see output like:
```
============================================================
Daily News Collector - Started at 2026-01-03 09:00:00
============================================================

📰 Collecting news from various sources...
Collecting news for: US Politics
Collecting news for: China Politics
...
✓ Collected 35 articles across 7 categories

📝 Formatting news report...

📧 Sending email to richardwu710@163.com...
Connecting to smtp.163.com:465
✓ Email sent successfully to richardwu710@163.com

============================================================
✓ News digest sent successfully!
============================================================
```

### Step 5: Set Up Daily Automation

Run the setup script to create a cron job:

```bash
./setup_cron.sh
```

This will:
- Make the Python script executable
- Create a cron job that runs daily at 9:00 AM
- Set up logging to `news_collector.log`

### Step 6: Verify Cron Job

Check that the cron job was created:

```bash
crontab -l
```

You should see:
```
0 9 * * * cd /vercel/sandbox && /usr/bin/python3 /vercel/sandbox/news_collector_enhanced.py >> /vercel/sandbox/news_collector.log 2>&1
```

## Usage

### Manual Execution

Run the script anytime:
```bash
python3 news_collector_enhanced.py
```

### View Logs

Check the execution logs:
```bash
tail -f news_collector.log
```

### Modify Schedule

To change the execution time, edit the cron job:
```bash
crontab -e
```

Cron time format: `minute hour day month weekday`
- `0 9 * * *` - 9:00 AM daily
- `0 8 * * *` - 8:00 AM daily
- `0 18 * * *` - 6:00 PM daily
- `0 9 * * 1-5` - 9:00 AM weekdays only

### Remove Cron Job

To stop the automated emails:
```bash
crontab -e
```
Then delete the line containing `news_collector_enhanced.py`

## Troubleshooting

### Email Not Sending

1. **Check credentials**: Verify email and password in `email_config.json`
2. **App-specific password**: Use authorization code from 163.com, not your regular password
3. **SMTP enabled**: Ensure SMTP is enabled in your 163.com email settings
4. **Firewall**: Check if port 465 is not blocked
5. **Test connection**:
```bash
python3 -c "import smtplib; smtplib.SMTP_SSL('smtp.163.com', 465).quit(); print('Connection OK')"
```

### No News Articles

1. **NewsAPI key**: Add a valid API key to `email_config.json`
2. **Internet connection**: Ensure the server has internet access
3. **API limits**: Free NewsAPI accounts have rate limits (100 requests/day)

### Cron Job Not Running

1. **Check cron service**:
```bash
systemctl status cron
# or
service cron status
```

2. **Check logs**:
```bash
tail -f news_collector.log
grep CRON /var/log/syslog
```

3. **Verify paths**: Ensure absolute paths are used in crontab

### Permission Issues

Make scripts executable:
```bash
chmod +x news_collector_enhanced.py
chmod +x setup_cron.sh
```

## Customization

### Change News Topics

Edit the `topics` dictionary in `news_collector_enhanced.py`:

```python
self.topics = {
    "Your Category": [
        "search keyword 1",
        "search keyword 2"
    ]
}
```

### Modify Email Template

Edit the `format_news_html()` method in `news_collector_enhanced.py` to customize:
- Colors and styling
- Layout and structure
- Content sections

### Change Recipient

Update `recipient_email` in `email_config.json`:
```json
{
  "recipient_email": "new_email@example.com"
}
```

## Advanced Configuration

### Multiple Recipients

To send to multiple recipients, modify the email sending code:

```python
message["To"] = ", ".join(["email1@example.com", "email2@example.com"])
```

### Add Attachments

To include PDF or other attachments, add to the email message:

```python
from email.mime.base import MIMEBase
from email import encoders

with open("report.pdf", "rb") as f:
    part = MIMEBase("application", "octet-stream")
    part.set_payload(f.read())
    encoders.encode_base64(part)
    part.add_header("Content-Disposition", "attachment; filename=report.pdf")
    message.attach(part)
```

### Use Different Email Provider

For Gmail, update `email_config.json`:
```json
{
  "smtp_server": "smtp.gmail.com",
  "smtp_port": 587,
  "sender_email": "your_email@gmail.com",
  "sender_password": "your_app_password"
}
```

**Note:** Gmail requires an App Password (not your regular password)

## Security Best Practices

1. **Protect config file**:
```bash
chmod 600 email_config.json
```

2. **Use environment variables** (alternative to config file):
```bash
export SENDER_EMAIL="your_email@163.com"
export SENDER_PASSWORD="your_password"
```

3. **Never commit credentials** to version control:
```bash
echo "email_config.json" >> .gitignore
```

## Support

For issues or questions:
- Check the logs: `tail -f news_collector.log`
- Review error messages in the console output
- Verify all configuration settings
- Ensure dependencies are installed

## License

This project is part of the DeepSeek-V3 repository and follows the same license terms.

---

**Last Updated:** January 3, 2026
