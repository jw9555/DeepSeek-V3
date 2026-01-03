#!/usr/bin/env python3
"""
Daily News Collector for U.S. and China Politics, Economy, and Financial Markets
Sends automated email reports every day at 9 AM
"""

import os
import sys
import json
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from typing import List, Dict

class NewsCollector:
    """Collects news from various sources about U.S. and China"""
    
    def __init__(self):
        self.topics = [
            "United States politics latest news",
            "China politics latest news",
            "US economy news today",
            "China economy news today",
            "US stock market news",
            "China financial market news",
            "US-China relations news"
        ]
        
    def search_news(self, query: str) -> Dict:
        """
        Search for news using a web search API
        For production, you would use NewsAPI, Google News API, or similar
        """
        try:
            # Using a simple news aggregation approach
            # In production, replace with actual API calls to NewsAPI, Google News, etc.
            
            # Placeholder for news search results
            # You should integrate with actual news APIs like:
            # - NewsAPI (https://newsapi.org/)
            # - Google News API
            # - Bing News Search API
            
            return {
                "query": query,
                "articles": [],
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error searching news for '{query}': {e}")
            return {"query": query, "articles": [], "error": str(e)}
    
    def collect_all_news(self) -> List[Dict]:
        """Collect news for all topics"""
        all_news = []
        
        for topic in self.topics:
            print(f"Collecting news for: {topic}")
            news_data = self.search_news(topic)
            all_news.append(news_data)
        
        return all_news
    
    def format_news_html(self, news_data: List[Dict]) -> str:
        """Format collected news into HTML email"""
        current_date = datetime.now().strftime("%B %d, %Y")
        
        html = f"""
        <html>
        <head>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                h1 {{
                    color: #2c3e50;
                    border-bottom: 3px solid #3498db;
                    padding-bottom: 10px;
                }}
                h2 {{
                    color: #34495e;
                    margin-top: 30px;
                    border-left: 4px solid #3498db;
                    padding-left: 10px;
                }}
                .article {{
                    background-color: #f8f9fa;
                    padding: 15px;
                    margin: 10px 0;
                    border-radius: 5px;
                    border-left: 3px solid #3498db;
                }}
                .article-title {{
                    font-weight: bold;
                    color: #2c3e50;
                    margin-bottom: 5px;
                }}
                .article-source {{
                    color: #7f8c8d;
                    font-size: 0.9em;
                }}
                .article-description {{
                    margin-top: 10px;
                }}
                .footer {{
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 1px solid #ddd;
                    color: #7f8c8d;
                    font-size: 0.9em;
                    text-align: center;
                }}
                .section {{
                    margin-bottom: 30px;
                }}
            </style>
        </head>
        <body>
            <h1>📰 Daily News Digest - {current_date}</h1>
            <p>Your daily briefing on U.S. and China politics, economy, and financial markets.</p>
        """
        
        # Group news by category
        categories = {
            "🏛️ Politics": ["politics", "relations"],
            "💼 Economy": ["economy"],
            "📈 Financial Markets": ["stock market", "financial market"]
        }
        
        for category_name, keywords in categories.items():
            html += f'<div class="section"><h2>{category_name}</h2>'
            
            for news_item in news_data:
                query = news_item.get("query", "").lower()
                if any(keyword in query for keyword in keywords):
                    html += f'<h3 style="color: #555;">{news_item.get("query")}</h3>'
                    
                    articles = news_item.get("articles", [])
                    if articles:
                        for article in articles[:5]:  # Limit to 5 articles per topic
                            html += f"""
                            <div class="article">
                                <div class="article-title">{article.get('title', 'No title')}</div>
                                <div class="article-source">Source: {article.get('source', 'Unknown')} | 
                                {article.get('publishedAt', 'Date unknown')}</div>
                                <div class="article-description">{article.get('description', '')}</div>
                                <a href="{article.get('url', '#')}" target="_blank">Read more →</a>
                            </div>
                            """
                    else:
                        html += '<p style="color: #7f8c8d; font-style: italic;">No recent articles found for this topic.</p>'
            
            html += '</div>'
        
        html += """
            <div class="footer">
                <p>This is an automated daily news digest.</p>
                <p>Generated on """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """</p>
            </div>
        </body>
        </html>
        """
        
        return html


class EmailSender:
    """Handles email sending functionality"""
    
    def __init__(self, config_file: str = "email_config.json"):
        self.config = self.load_config(config_file)
    
    def load_config(self, config_file: str) -> Dict:
        """Load email configuration from file"""
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                return json.load(f)
        else:
            # Return default configuration structure
            return {
                "smtp_server": "smtp.163.com",
                "smtp_port": 465,
                "sender_email": "",
                "sender_password": "",
                "recipient_email": "richardwu710@163.com"
            }
    
    def send_email(self, subject: str, html_content: str) -> bool:
        """Send email with HTML content"""
        try:
            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.config["sender_email"]
            message["To"] = self.config["recipient_email"]
            
            # Attach HTML content
            html_part = MIMEText(html_content, "html")
            message.attach(html_part)
            
            # Connect to SMTP server and send
            print(f"Connecting to {self.config['smtp_server']}:{self.config['smtp_port']}")
            
            if self.config["smtp_port"] == 465:
                # Use SSL
                with smtplib.SMTP_SSL(self.config["smtp_server"], self.config["smtp_port"]) as server:
                    server.login(self.config["sender_email"], self.config["sender_password"])
                    server.send_message(message)
            else:
                # Use TLS
                with smtplib.SMTP(self.config["smtp_server"], self.config["smtp_port"]) as server:
                    server.starttls()
                    server.login(self.config["sender_email"], self.config["sender_password"])
                    server.send_message(message)
            
            print(f"Email sent successfully to {self.config['recipient_email']}")
            return True
            
        except Exception as e:
            print(f"Error sending email: {e}")
            return False


def main():
    """Main function to collect news and send email"""
    print(f"Starting news collection at {datetime.now()}")
    
    # Initialize collector and email sender
    collector = NewsCollector()
    email_sender = EmailSender()
    
    # Collect news
    print("Collecting news from various sources...")
    news_data = collector.collect_all_news()
    
    # Format news as HTML
    print("Formatting news report...")
    html_content = collector.format_news_html(news_data)
    
    # Send email
    subject = f"Daily News Digest - {datetime.now().strftime('%B %d, %Y')}"
    print("Sending email...")
    
    success = email_sender.send_email(subject, html_content)
    
    if success:
        print("News digest sent successfully!")
    else:
        print("Failed to send news digest.")
        sys.exit(1)


if __name__ == "__main__":
    main()
