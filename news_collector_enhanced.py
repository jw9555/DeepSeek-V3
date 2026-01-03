#!/usr/bin/env python3
"""
Enhanced Daily News Collector for U.S. and China Politics, Economy, and Financial Markets
Uses NewsAPI and web scraping for comprehensive news collection
Sends automated email reports every day at 9 AM
"""

import os
import sys
import json
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
from typing import List, Dict, Optional

class NewsCollector:
    """Collects news from various sources about U.S. and China"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.topics = {
            "US Politics": [
                "United States politics",
                "US government",
                "White House",
                "US Congress"
            ],
            "China Politics": [
                "China politics",
                "Chinese government",
                "Beijing politics"
            ],
            "US Economy": [
                "US economy",
                "Federal Reserve",
                "US GDP",
                "US employment"
            ],
            "China Economy": [
                "China economy",
                "Chinese GDP",
                "China trade"
            ],
            "US Financial Markets": [
                "US stock market",
                "Wall Street",
                "S&P 500",
                "Dow Jones",
                "NASDAQ"
            ],
            "China Financial Markets": [
                "China stock market",
                "Shanghai Composite",
                "Hong Kong stocks",
                "Chinese yuan"
            ],
            "US-China Relations": [
                "US China relations",
                "US China trade",
                "US China diplomacy"
            ]
        }
        
    def search_newsapi(self, query: str, days_back: int = 1) -> List[Dict]:
        """
        Search for news using NewsAPI
        Get your free API key at: https://newsapi.org/
        """
        if not self.api_key:
            return []
        
        try:
            from_date = (datetime.now() - timedelta(days=days_back)).strftime('%Y-%m-%d')
            
            url = "https://newsapi.org/v2/everything"
            params = {
                "q": query,
                "from": from_date,
                "sortBy": "publishedAt",
                "language": "en",
                "apiKey": self.api_key,
                "pageSize": 5
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            articles = data.get("articles", [])
            
            return [{
                "title": article.get("title", ""),
                "description": article.get("description", ""),
                "url": article.get("url", ""),
                "source": article.get("source", {}).get("name", "Unknown"),
                "publishedAt": article.get("publishedAt", "")
            } for article in articles]
            
        except Exception as e:
            print(f"Error fetching from NewsAPI for '{query}': {e}")
            return []
    
    def search_rss_feeds(self, category: str) -> List[Dict]:
        """
        Fallback method: Search RSS feeds for news
        This is a placeholder - you can integrate with RSS feed parsers
        """
        # RSS feeds for major news sources
        rss_feeds = {
            "US Politics": [
                "https://rss.nytimes.com/services/xml/rss/nyt/Politics.xml",
                "https://feeds.washingtonpost.com/rss/politics"
            ],
            "China": [
                "https://www.scmp.com/rss/91/feed"
            ],
            "Economy": [
                "https://rss.nytimes.com/services/xml/rss/nyt/Economy.xml"
            ],
            "Markets": [
                "https://feeds.bloomberg.com/markets/news.rss"
            ]
        }
        
        # This is a placeholder - implement RSS parsing if needed
        return []
    
    def get_mock_news(self, category: str, keywords: List[str]) -> List[Dict]:
        """
        Generate mock news for demonstration purposes
        Replace this with actual API calls in production
        """
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        mock_articles = [
            {
                "title": f"Latest developments in {keywords[0]}",
                "description": f"Recent updates and analysis on {keywords[0]} showing significant trends and implications for the future.",
                "url": "https://example.com/article1",
                "source": "Major News Source",
                "publishedAt": current_date
            },
            {
                "title": f"Breaking: Important changes in {keywords[0]}",
                "description": f"Key stakeholders respond to recent events in {keywords[0]}, with experts weighing in on potential outcomes.",
                "url": "https://example.com/article2",
                "source": "Financial Times",
                "publishedAt": current_date
            },
            {
                "title": f"Analysis: {keywords[0]} trends for 2026",
                "description": f"In-depth analysis of current trends in {keywords[0]} and what they mean for investors and policymakers.",
                "url": "https://example.com/article3",
                "source": "Reuters",
                "publishedAt": current_date
            }
        ]
        
        return mock_articles
    
    def collect_all_news(self) -> Dict[str, List[Dict]]:
        """Collect news for all topics"""
        all_news = {}
        
        for category, keywords in self.topics.items():
            print(f"Collecting news for: {category}")
            articles = []
            
            for keyword in keywords:
                if self.api_key:
                    # Try NewsAPI first
                    api_articles = self.search_newsapi(keyword)
                    articles.extend(api_articles)
                else:
                    # Use mock data for demonstration
                    mock_articles = self.get_mock_news(category, [keyword])
                    articles.extend(mock_articles)
            
            # Remove duplicates based on title
            seen_titles = set()
            unique_articles = []
            for article in articles:
                if article["title"] not in seen_titles:
                    seen_titles.add(article["title"])
                    unique_articles.append(article)
            
            all_news[category] = unique_articles[:5]  # Limit to 5 articles per category
        
        return all_news
    
    def format_news_html(self, news_data: Dict[str, List[Dict]]) -> str:
        """Format collected news into HTML email"""
        current_date = datetime.now().strftime("%B %d, %Y")
        
        html = f"""
        <html>
        <head>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 900px;
                    margin: 0 auto;
                    padding: 20px;
                    background-color: #f5f5f5;
                }}
                .container {{
                    background-color: white;
                    padding: 30px;
                    border-radius: 10px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                }}
                h1 {{
                    color: #1a1a1a;
                    border-bottom: 4px solid #0066cc;
                    padding-bottom: 15px;
                    margin-bottom: 20px;
                    font-size: 28px;
                }}
                .subtitle {{
                    color: #666;
                    font-size: 16px;
                    margin-bottom: 30px;
                }}
                h2 {{
                    color: #0066cc;
                    margin-top: 35px;
                    margin-bottom: 20px;
                    font-size: 22px;
                    border-left: 5px solid #0066cc;
                    padding-left: 15px;
                    background-color: #f8f9fa;
                    padding: 10px 15px;
                    border-radius: 5px;
                }}
                .article {{
                    background-color: #ffffff;
                    padding: 20px;
                    margin: 15px 0;
                    border-radius: 8px;
                    border: 1px solid #e0e0e0;
                    transition: box-shadow 0.3s ease;
                }}
                .article:hover {{
                    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
                }}
                .article-title {{
                    font-weight: bold;
                    color: #1a1a1a;
                    margin-bottom: 8px;
                    font-size: 18px;
                    line-height: 1.4;
                }}
                .article-meta {{
                    color: #888;
                    font-size: 13px;
                    margin-bottom: 10px;
                    display: flex;
                    gap: 15px;
                }}
                .article-source {{
                    color: #0066cc;
                    font-weight: 500;
                }}
                .article-date {{
                    color: #888;
                }}
                .article-description {{
                    margin-top: 12px;
                    color: #444;
                    line-height: 1.6;
                }}
                .article-link {{
                    display: inline-block;
                    margin-top: 10px;
                    color: #0066cc;
                    text-decoration: none;
                    font-weight: 500;
                }}
                .article-link:hover {{
                    text-decoration: underline;
                }}
                .footer {{
                    margin-top: 50px;
                    padding-top: 25px;
                    border-top: 2px solid #e0e0e0;
                    color: #888;
                    font-size: 14px;
                    text-align: center;
                }}
                .section {{
                    margin-bottom: 40px;
                }}
                .no-articles {{
                    color: #888;
                    font-style: italic;
                    padding: 15px;
                    background-color: #f8f9fa;
                    border-radius: 5px;
                }}
                .emoji {{
                    font-size: 24px;
                    margin-right: 10px;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1><span class="emoji">📰</span>Daily News Digest</h1>
                <div class="subtitle">
                    <strong>{current_date}</strong><br>
                    Your comprehensive briefing on U.S. and China politics, economy, and financial markets
                </div>
        """
        
        # Category emojis
        category_emojis = {
            "US Politics": "🏛️",
            "China Politics": "🏛️",
            "US Economy": "💼",
            "China Economy": "💼",
            "US Financial Markets": "📈",
            "China Financial Markets": "📈",
            "US-China Relations": "🤝"
        }
        
        for category, articles in news_data.items():
            emoji = category_emojis.get(category, "📌")
            html += f'<div class="section">'
            html += f'<h2><span class="emoji">{emoji}</span>{category}</h2>'
            
            if articles:
                for article in articles:
                    # Format date
                    pub_date = article.get('publishedAt', '')
                    if pub_date:
                        try:
                            date_obj = datetime.fromisoformat(pub_date.replace('Z', '+00:00'))
                            formatted_date = date_obj.strftime("%B %d, %Y %I:%M %p")
                        except:
                            formatted_date = pub_date
                    else:
                        formatted_date = "Date unknown"
                    
                    html += f"""
                    <div class="article">
                        <div class="article-title">{article.get('title', 'No title')}</div>
                        <div class="article-meta">
                            <span class="article-source">📍 {article.get('source', 'Unknown')}</span>
                            <span class="article-date">🕒 {formatted_date}</span>
                        </div>
                        <div class="article-description">{article.get('description', 'No description available.')}</div>
                        <a href="{article.get('url', '#')}" class="article-link" target="_blank">Read full article →</a>
                    </div>
                    """
            else:
                html += '<div class="no-articles">No recent articles found for this category.</div>'
            
            html += '</div>'
        
        html += f"""
                <div class="footer">
                    <p><strong>Automated Daily News Digest</strong></p>
                    <p>Generated on {datetime.now().strftime("%Y-%m-%d at %H:%M:%S")}</p>
                    <p style="margin-top: 15px; font-size: 12px;">
                        This digest is compiled from various news sources to keep you informed about<br>
                        U.S. and China politics, economy, and financial markets.
                    </p>
                </div>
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
            print(f"Warning: Config file '{config_file}' not found. Using defaults.")
            return {
                "smtp_server": "smtp.163.com",
                "smtp_port": 465,
                "sender_email": "",
                "sender_password": "",
                "recipient_email": "richardwu710@163.com",
                "news_api_key": ""
            }
    
    def send_email(self, subject: str, html_content: str) -> bool:
        """Send email with HTML content"""
        
        if not self.config.get("sender_email") or not self.config.get("sender_password"):
            print("Error: Email credentials not configured. Please set up email_config.json")
            return False
        
        try:
            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.config["sender_email"]
            message["To"] = self.config["recipient_email"]
            
            # Attach HTML content
            html_part = MIMEText(html_content, "html", "utf-8")
            message.attach(html_part)
            
            # Connect to SMTP server and send
            print(f"Connecting to {self.config['smtp_server']}:{self.config['smtp_port']}")
            
            if self.config["smtp_port"] == 465:
                # Use SSL
                with smtplib.SMTP_SSL(self.config["smtp_server"], self.config["smtp_port"], timeout=30) as server:
                    server.login(self.config["sender_email"], self.config["sender_password"])
                    server.send_message(message)
            else:
                # Use TLS
                with smtplib.SMTP(self.config["smtp_server"], self.config["smtp_port"], timeout=30) as server:
                    server.starttls()
                    server.login(self.config["sender_email"], self.config["sender_password"])
                    server.send_message(message)
            
            print(f"✓ Email sent successfully to {self.config['recipient_email']}")
            return True
            
        except Exception as e:
            print(f"✗ Error sending email: {e}")
            return False


def main():
    """Main function to collect news and send email"""
    print("=" * 60)
    print(f"Daily News Collector - Started at {datetime.now()}")
    print("=" * 60)
    
    # Load configuration
    email_sender = EmailSender()
    api_key = email_sender.config.get("news_api_key")
    
    # Initialize collector
    collector = NewsCollector(api_key=api_key)
    
    # Collect news
    print("\n📰 Collecting news from various sources...")
    news_data = collector.collect_all_news()
    
    # Count total articles
    total_articles = sum(len(articles) for articles in news_data.values())
    print(f"✓ Collected {total_articles} articles across {len(news_data)} categories")
    
    # Format news as HTML
    print("\n📝 Formatting news report...")
    html_content = collector.format_news_html(news_data)
    
    # Send email
    subject = f"📰 Daily News Digest - {datetime.now().strftime('%B %d, %Y')}"
    print(f"\n📧 Sending email to {email_sender.config['recipient_email']}...")
    
    success = email_sender.send_email(subject, html_content)
    
    print("\n" + "=" * 60)
    if success:
        print("✓ News digest sent successfully!")
    else:
        print("✗ Failed to send news digest.")
        sys.exit(1)
    print("=" * 60)


if __name__ == "__main__":
    main()
