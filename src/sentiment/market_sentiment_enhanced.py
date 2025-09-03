#!/usr/bin/env python3
"""
Enhanced Market Sentiment Analyzer
Fetches news from multiple sources and formats them in clean, LLM-friendly format
"""

import requests
import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
import feedparser
from utils.config import Config

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class EnhancedMarketSentimentAnalyzer:
    """Enhanced sentiment analyzer with clean output formatting"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        # News sources configuration
        self.news_sources = {
            'crypto_news': {
                'coindesk': 'https://www.coindesk.com/arc/outboundfeeds/rss/',
                'cointelegraph': 'https://cointelegraph.com/rss',
                'bitcoin_com': 'https://news.bitcoin.com/feed/',
                'decrypt': 'https://decrypt.co/feed',
                'the_block': 'https://www.theblock.co/rss.xml'
            },
            'financial_news': {
                'reuters_crypto': 'https://www.reuters.com/tools/rss',
                'bloomberg_crypto': 'https://feeds.bloomberg.com/markets/news.rss',
                'cnbc_crypto': 'https://www.cnbc.com/id/10000664/device/rss/rss.html'
            },
            'reddit_sentiment': {
                'cryptocurrency': 'https://www.reddit.com/r/cryptocurrency/hot.json',
                'bitcoin': 'https://www.reddit.com/r/Bitcoin/hot.json',
                'ethereum': 'https://www.reddit.com/r/ethereum/hot.json'
            }
        }
        
        # Enhanced keywords for sentiment analysis
        self.sentiment_keywords = {
            'positive': [
                'bullish', 'surge', 'rally', 'gain', 'up', 'positive', 'growth', 'adoption', 
                'institutional', 'partnership', 'launch', 'expansion', 'innovation', 'breakthrough',
                'success', 'profit', 'revenue', 'investment', 'funding', 'approval', 'greenlight'
            ],
            'negative': [
                'bearish', 'crash', 'drop', 'decline', 'down', 'negative', 'regulation', 'ban', 
                'hack', 'scam', 'fear', 'sell-off', 'dump', 'correction', 'bear market', 'recession',
                'crisis', 'warning', 'risk', 'volatility', 'uncertainty', 'concern'
            ],
            'neutral': [
                'stable', 'consolidation', 'sideways', 'range', 'support', 'resistance', 'technical',
                'analysis', 'chart', 'pattern', 'indicator', 'trend', 'momentum', 'volume'
            ]
        }
    
    def clean_html(self, text: str) -> str:
        """Remove HTML tags and clean text"""
        if not text:
            return ""
        
        # Remove HTML tags
        soup = BeautifulSoup(text, 'html.parser')
        clean_text = soup.get_text()
        
        # Clean up extra whitespace and newlines
        clean_text = re.sub(r'\s+', ' ', clean_text)
        clean_text = re.sub(r'\n+', ' ', clean_text)
        clean_text = clean_text.strip()
        
        return clean_text
    
    def fetch_rss_feed(self, url: str, max_articles: int = 10) -> List[Dict]:
        """Fetch articles from RSS feed with cleaned content"""
        try:
            feed = feedparser.parse(url)
            articles = []
            
            for entry in feed.entries[:max_articles]:
                # Clean the summary text
                clean_summary = self.clean_html(entry.get('summary', ''))
                
                article = {
                    'title': self.clean_html(entry.get('title', '')),
                    'summary': clean_summary,
                    'link': entry.get('link', ''),
                    'published': entry.get('published', ''),
                    'source': urlparse(url).netloc,
                    'type': 'rss'
                }
                articles.append(article)
            
            return articles
            
        except Exception as e:
            logger.error(f"Error fetching RSS feed {url}: {e}")
            return []
    
    def fetch_reddit_posts(self, subreddit: str, max_posts: int = 10) -> List[Dict]:
        """Fetch hot posts from Reddit subreddit"""
        try:
            url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit={max_posts}"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            posts = []
            
            for post in data['data']['children']:
                post_data = post['data']
                
                # Clean content text
                clean_content = self.clean_html(post_data.get('selftext', ''))
                
                reddit_post = {
                    'title': self.clean_html(post_data.get('title', '')),
                    'content': clean_content,
                    'score': post_data.get('score', 0),
                    'comments': post_data.get('num_comments', 0),
                    'link': f"https://reddit.com{post_data.get('permalink', '')}",
                    'source': f"r/{subreddit}",
                    'type': 'reddit'
                }
                posts.append(reddit_post)
            
            return posts
            
        except Exception as e:
            logger.error(f"Error fetching Reddit posts from r/{subreddit}: {e}")
            return []
    
    def analyze_sentiment(self, text: str) -> Dict:
        """Enhanced sentiment analysis based on keyword matching"""
        text_lower = text.lower()
        
        positive_count = sum(1 for word in self.sentiment_keywords['positive'] if word in text_lower)
        negative_count = sum(1 for word in self.sentiment_keywords['negative'] if word in text_lower)
        neutral_count = sum(1 for word in self.sentiment_keywords['neutral'] if word in text_lower)
        
        total_keywords = positive_count + negative_count + neutral_count
        
        if total_keywords == 0:
            sentiment = 'neutral'
            confidence = 0.0
        else:
            if positive_count > negative_count:
                sentiment = 'positive'
                confidence = positive_count / total_keywords
            elif negative_count > positive_count:
                sentiment = 'negative'
                confidence = negative_count / total_keywords
            else:
                sentiment = 'neutral'
                confidence = neutral_count / total_keywords
        
        return {
            'sentiment': sentiment,
            'confidence': round(confidence, 2),
            'positive_score': positive_count,
            'negative_score': negative_count,
            'neutral_score': neutral_count
        }
    
    def fetch_crypto_news(self, max_articles: int = 15) -> List[Dict]:
        """Fetch crypto news from multiple sources"""
        all_articles = []
        
        for source_name, url in self.news_sources['crypto_news'].items():
            try:
                articles = self.fetch_rss_feed(url, max_articles // len(self.news_sources['crypto_news']))
                for article in articles:
                    article['sentiment'] = self.analyze_sentiment(article['title'] + ' ' + article['summary'])
                all_articles.extend(articles)
                time.sleep(1)  # Be respectful to servers
            except Exception as e:
                logger.error(f"Error fetching from {source_name}: {e}")
        
        return all_articles
    
    def fetch_financial_news(self, max_articles: int = 10) -> List[Dict]:
        """Fetch financial news from major sources"""
        all_articles = []
        
        for source_name, url in self.news_sources['financial_news'].items():
            try:
                articles = self.fetch_rss_feed(url, max_articles // len(self.news_sources['financial_news']))
                for article in articles:
                    article['sentiment'] = self.analyze_sentiment(article['title'] + ' ' + article['summary'])
                all_articles.extend(articles)
                time.sleep(1)
            except Exception as e:
                logger.error(f"Error fetching from {source_name}: {e}")
        
        return all_articles
    
    def fetch_reddit_sentiment(self, max_posts: int = 15) -> List[Dict]:
        """Fetch Reddit posts and analyze sentiment"""
        all_posts = []
        
        for subreddit in self.news_sources['reddit_sentiment'].keys():
            try:
                posts = self.fetch_reddit_posts(subreddit, max_posts // len(self.news_sources['reddit_sentiment']))
                for post in posts:
                    post['sentiment'] = self.analyze_sentiment(post['title'] + ' ' + post['content'])
                all_posts.extend(posts)
                time.sleep(1)
            except Exception as e:
                logger.error(f"Error fetching from r/{subreddit}: {e}")
        
        return all_posts
    
    def generate_sentiment_summary(self, articles: List[Dict], posts: List[Dict]) -> Dict:
        """Generate overall sentiment summary with enhanced metrics"""
        all_content = articles + posts
        
        if not all_content:
            return {'error': 'No content available for analysis'}
        
        # Aggregate sentiment scores
        total_positive = sum(1 for item in all_content if item['sentiment']['sentiment'] == 'positive')
        total_negative = sum(1 for item in all_content if item['sentiment']['sentiment'] == 'negative')
        total_neutral = sum(1 for item in all_content if item['sentiment']['sentiment'] == 'neutral')
        total_items = len(all_content)
        
        # Calculate percentages
        positive_pct = (total_positive / total_items) * 100 if total_items > 0 else 0
        negative_pct = (total_negative / total_items) * 100 if total_items > 0 else 0
        neutral_pct = (total_neutral / total_items) * 100 if total_items > 0 else 0
        
        # Determine overall sentiment with confidence
        if positive_pct > negative_pct and positive_pct > neutral_pct:
            overall_sentiment = 'bullish'
            sentiment_strength = 'strong' if positive_pct > 60 else 'moderate'
        elif negative_pct > positive_pct and negative_pct > neutral_pct:
            overall_sentiment = 'bearish'
            sentiment_strength = 'strong' if negative_pct > 60 else 'moderate'
        else:
            overall_sentiment = 'neutral'
            sentiment_strength = 'mixed'
        
        return {
            'overall_sentiment': overall_sentiment,
            'sentiment_strength': sentiment_strength,
            'sentiment_distribution': {
                'positive': {'count': total_positive, 'percentage': round(positive_pct, 1)},
                'negative': {'count': total_negative, 'percentage': round(negative_pct, 1)},
                'neutral': {'count': total_neutral, 'percentage': round(neutral_pct, 1)}
            },
            'total_items_analyzed': total_items,
            'timestamp': datetime.now().isoformat()
        }
    
    def format_for_llm(self, articles: List[Dict], posts: List[Dict], summary: Dict) -> str:
        """Format all data in clean, LLM-friendly format"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        output = f"# MARKET SENTIMENT ANALYSIS REPORT\n"
        output += f"Generated: {timestamp}\n"
        output += f"Total Sources: {len(articles)} articles + {len(posts)} social posts\n\n"
        
        # Overall sentiment summary
        output += f"## OVERALL SENTIMENT: {summary['overall_sentiment'].upper()} ({summary['sentiment_strength'].upper()})\n"
        output += f"- Positive: {summary['sentiment_distribution']['positive']['percentage']}% ({summary['sentiment_distribution']['positive']['count']} items)\n"
        output += f"- Negative: {summary['sentiment_distribution']['negative']['percentage']}% ({summary['sentiment_distribution']['negative']['count']} items)\n"
        output += f"- Neutral: {summary['sentiment_distribution']['neutral']['percentage']}% ({summary['sentiment_distribution']['neutral']['count']} items)\n\n"
        
        # Top news articles (clean format)
        output += f"## TOP NEWS ARTICLES\n"
        for i, article in enumerate(articles[:10], 1):
            sentiment_emoji = "🟢" if article['sentiment']['sentiment'] == 'positive' else "🔴" if article['sentiment']['sentiment'] == 'negative' else "🟡"
            output += f"{i}. {sentiment_emoji} {article['title']}\n"
            output += f"   Source: {article['source']} | Sentiment: {article['sentiment']['sentiment']} (confidence: {article['sentiment']['confidence']})\n"
            output += f"   Summary: {article['summary'][:200]}...\n\n"
        
        # Top Reddit posts (clean format)
        if posts:
            output += f"## TOP SOCIAL MEDIA POSTS\n"
            for i, post in enumerate(posts[:8], 1):
                sentiment_emoji = "🟢" if post['sentiment']['sentiment'] == 'positive' else "🔴" if post['sentiment']['sentiment'] == 'negative' else "🟡"
                output += f"{i}. {sentiment_emoji} {post['title']}\n"
                output += f"   Source: {post['source']} | Score: {post['score']} | Sentiment: {post['sentiment']['sentiment']}\n"
                if post['content']:
                    output += f"   Content: {post['content'][:150]}...\n\n"
        
        # Market implications with enhanced analysis
        output += f"## MARKET IMPLICATIONS\n"
        if summary['overall_sentiment'] == 'bullish':
            output += f"🟢 Overall market sentiment is BULLISH ({summary['sentiment_strength'].upper()}). This suggests:\n"
            output += f"- Potential upward price movement\n"
            output += f"- Increased buying interest and FOMO\n"
            output += f"- Positive news flow and institutional adoption\n"
            output += f"- Market confidence in crypto fundamentals\n"
        elif summary['overall_sentiment'] == 'bearish':
            output += f"🔴 Overall market sentiment is BEARISH ({summary['sentiment_strength'].upper()}). This suggests:\n"
            output += f"- Potential downward price movement\n"
            output += f"- Increased selling pressure and fear\n"
            output += f"- Negative news flow and regulatory concerns\n"
            output += f"- Market uncertainty and risk aversion\n"
        else:
            output += f"🟡 Overall market sentiment is NEUTRAL ({summary['sentiment_strength'].upper()}). This suggests:\n"
            output += f"- Sideways price movement and consolidation\n"
            output += f"- Mixed market signals and indecision\n"
            output += f"- Balanced news flow with no clear direction\n"
            output += f"- Market waiting for catalyst or confirmation\n"
        
        # Trading recommendations
        output += f"\n## TRADING RECOMMENDATIONS\n"
        if summary['overall_sentiment'] == 'bullish':
            output += f"🟢 Consider:\n"
            output += f"- Accumulating positions on dips\n"
            output += f"- Setting higher price targets\n"
            output += f"- Monitoring for breakout opportunities\n"
        elif summary['overall_sentiment'] == 'bearish':
            output += f"🔴 Consider:\n"
            output += f"- Reducing exposure or hedging\n"
            output += f"- Setting stop losses\n"
            output += f"- Waiting for sentiment improvement\n"
        else:
            output += f"🟡 Consider:\n"
            output += f"- Range trading strategies\n"
            output += f"- Waiting for clear direction\n"
            output += f"- Monitoring key support/resistance levels\n"
        
        return output
    
    def run_full_analysis(self, save_to_file: bool = True) -> Dict:
        """Run complete sentiment analysis"""
        logger.info("Starting enhanced market sentiment analysis...")
        
        # Fetch data from all sources
        crypto_news = self.fetch_crypto_news()
        financial_news = self.fetch_financial_news()
        reddit_posts = self.fetch_reddit_sentiment()
        
        # Combine all articles
        all_articles = crypto_news + financial_news
        
        # Generate summary
        summary = self.generate_sentiment_summary(all_articles, reddit_posts)
        
        # Format for LLM
        llm_output = self.format_for_llm(all_articles, reddit_posts, summary)
        
        # Save to file if requested
        if save_to_file:
            from utils.paths import resolve_output_path
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"market_sentiment_enhanced_{timestamp}.txt"
            filepath = resolve_output_path(filename)
            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(llm_output)
                logger.info(f"Enhanced sentiment report saved to: {filepath}")
            except Exception as e:
                logger.error(f"Error saving report: {e}")
        
        return {
            'summary': summary,
            'articles': all_articles,
            'posts': reddit_posts,
            'llm_output': llm_output,
            'filename': str(filepath) if save_to_file else None
        }

def main():
    """Main function to run enhanced sentiment analysis"""
    analyzer = EnhancedMarketSentimentAnalyzer()
    
    try:
        print("🔍 Starting Enhanced Market Sentiment Analysis...")
        print("This may take a few minutes to fetch data from all sources...\n")
        
        results = analyzer.run_full_analysis(save_to_file=True)
        
        print("✅ Enhanced Analysis Complete!")
        print(f"📊 Overall Sentiment: {results['summary']['overall_sentiment'].upper()}")
        print(f"💪 Sentiment Strength: {results['summary']['sentiment_strength'].upper()}")
        print(f"📰 Articles Analyzed: {len(results['articles'])}")
        print(f"💬 Social Posts: {len(results['posts'])}")
        
        if results['filename']:
            print(f"📄 Full Report: {results['filename']}")
        
        # Display summary
        print("\n" + "="*60)
        print(results['llm_output'])
        
    except Exception as e:
        logger.error(f"Error in main analysis: {e}")
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()

