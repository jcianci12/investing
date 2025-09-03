#!/usr/bin/env python3
"""
Comprehensive Market Analysis Tool
Combines technical analysis and sentiment analysis for complete market overview
"""

import json
from datetime import datetime
from typing import Dict, List
import logging
from pathlib import Path

from main import InvestingTool
from sentiment.market_sentiment_enhanced import EnhancedMarketSentimentAnalyzer

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ComprehensiveMarketAnalyzer:
    """Combines technical and sentiment analysis for comprehensive market view"""
    
    def __init__(self):
        self.investing_tool = InvestingTool()
        self.sentiment_analyzer = EnhancedMarketSentimentAnalyzer()
    
    def run_technical_analysis(self, symbols: List[str] = None, timeframe: str = '1d', limit: int = 100) -> Dict:
        """Run technical analysis on specified symbols"""
        if symbols is None:
            symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT']
        
        logger.info(f"Running technical analysis on {symbols}")
        return self.investing_tool.analyze_markets(symbols, timeframe, limit)
    
    def run_sentiment_analysis(self) -> Dict:
        """Run sentiment analysis on news and social media"""
        logger.info("Running sentiment analysis")
        return self.sentiment_analyzer.run_full_analysis(save_to_file=False)
    
    def generate_comprehensive_report(self, technical_data: Dict, sentiment_data: Dict) -> str:
        """Generate comprehensive market analysis report for LLM"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        report = f"# COMPREHENSIVE MARKET ANALYSIS REPORT\n"
        report += f"Generated: {timestamp}\n"
        report += f"Combining Technical Analysis + Market Sentiment\n\n"
        
        # Technical Analysis Summary
        report += f"## TECHNICAL ANALYSIS SUMMARY\n"
        if technical_data:
            for symbol, data in technical_data.items():
                if 'analysis' in data and data['analysis']:
                    analysis = data['analysis']
                    current_price = data.get('current_price', {})
                    price_str = f"${current_price.get('price', 0):,.2f}" if current_price else "N/A"
                    
                    report += f"### {symbol} - {price_str}\n"
                    
                    # Sentiment from technical analysis
                    if 'signals' in analysis and analysis['signals']:
                        signals = analysis['signals']
                        if isinstance(signals, dict) and 'summary' in signals:
                            sentiment = signals['summary'].get('overall_sentiment', 'neutral')
                            emoji = "🟢" if sentiment == 'bullish' else "🔴" if sentiment == 'bearish' else "🟡"
                            report += f"Technical Sentiment: {emoji} {sentiment.upper()}\n"
                    
                    # Risk metrics
                    if 'risk_metrics' in analysis and analysis['risk_metrics']:
                        risk = analysis['risk_metrics']
                        report += f"- Volatility: {risk.get('volatility', 0):.2%}\n"
                        report += f"- Sharpe Ratio: {risk.get('sharpe_ratio', 0):.2f}\n"
                        report += f"- Max Drawdown: {risk.get('max_drawdown', 0):.2%}\n"
                    
                    report += "\n"
        else:
            report += "No technical data available\n\n"
        
        # Sentiment Analysis Summary
        report += f"## MARKET SENTIMENT SUMMARY\n"
        if sentiment_data and 'summary' in sentiment_data:
            summary = sentiment_data['summary']
            report += f"Overall Sentiment: {summary['overall_sentiment'].upper()} ({summary['sentiment_strength'].upper()})\n"
            report += f"Sentiment Distribution:\n"
            for sentiment_type, data in summary['sentiment_distribution'].items():
                report += f"- {sentiment_type.title()}: {data['percentage']}% ({data['count']} items)\n"
        else:
            report += "No sentiment data available\n\n"
        
        # Market Implications
        report += f"\n## MARKET IMPLICATIONS\n"
        
        # Combine technical and sentiment signals
        technical_bullish = 0
        technical_bearish = 0
        technical_neutral = 0
        
        if technical_data:
            for symbol, data in technical_data.items():
                if 'analysis' in data and data['analysis']:
                    analysis = data['analysis']
                    if 'signals' in analysis and analysis['signals']:
                        signals = analysis['signals']
                        if isinstance(signals, dict) and 'summary' in signals:
                            sentiment = signals['summary'].get('overall_sentiment', 'neutral')
                            if sentiment == 'bullish':
                                technical_bullish += 1
                            elif sentiment == 'bearish':
                                technical_bearish += 1
                            else:
                                technical_neutral += 1
        
        # Determine combined market outlook
        if technical_bullish > technical_bearish and sentiment_data and sentiment_data.get('summary', {}).get('overall_sentiment') == 'bullish':
            outlook = "STRONGLY BULLISH"
            report += f"🟢 Combined Outlook: {outlook}\n"
            report += f"- Technical indicators show bullish momentum\n"
            report += f"- Market sentiment is positive\n"
            report += f"- Consider accumulating positions\n"
        elif technical_bearish > technical_bullish and sentiment_data and sentiment_data.get('summary', {}).get('overall_sentiment') == 'bearish':
            outlook = "STRONGLY BEARISH"
            report += f"🔴 Combined Outlook: {outlook}\n"
            report += f"- Technical indicators show bearish momentum\n"
            report += f"- Market sentiment is negative\n"
            report += f"- Consider reducing exposure\n"
        elif technical_bullish > technical_bearish or (sentiment_data and sentiment_data.get('summary', {}).get('overall_sentiment') == 'bullish'):
            outlook = "MODERATELY BULLISH"
            report += f"🟢 Combined Outlook: {outlook}\n"
            report += f"- Mixed signals but leaning bullish\n"
            report += f"- Monitor for confirmation\n"
        elif technical_bearish > technical_bullish or (sentiment_data and sentiment_data.get('summary', {}).get('overall_sentiment') == 'bearish'):
            outlook = "MODERATELY BEARISH"
            report += f"🔴 Combined Outlook: {outlook}\n"
            report += f"- Mixed signals but leaning bearish\n"
            report += f"- Monitor for confirmation\n"
        else:
            outlook = "NEUTRAL/MIXED"
            report += f"🟡 Combined Outlook: {outlook}\n"
            report += f"- Conflicting signals\n"
            report += f"- Market in consolidation phase\n"
        
        # Trading Recommendations
        report += f"\n## TRADING RECOMMENDATIONS\n"
        if 'STRONGLY BULLISH' in outlook:
            report += f"🟢 Strong Buy Signals:\n"
            report += f"- Enter long positions\n"
            report += f"- Set stop losses below key support\n"
            report += f"- Target higher resistance levels\n"
        elif 'MODERATELY BULLISH' in outlook:
            report += f"🟢 Moderate Buy Signals:\n"
            report += f"- Consider partial positions\n"
            report += f"- Wait for confirmation\n"
            report += f"- Monitor key levels\n"
        elif 'STRONGLY BEARISH' in outlook:
            report += f"🔴 Strong Sell Signals:\n"
            report += f"- Exit long positions\n"
            report += f"- Consider short positions\n"
            report += f"- Set tight stop losses\n"
        elif 'MODERATELY BEARISH' in outlook:
            report += f"🔴 Moderate Sell Signals:\n"
            report += f"- Reduce exposure\n"
            report += f"- Wait for confirmation\n"
            report += f"- Monitor support levels\n"
        else:
            report += f"🟡 Neutral Strategy:\n"
            report += f"- Range trading opportunities\n"
            report += f"- Wait for clear direction\n"
            report += f"- Monitor breakout levels\n"
        
        # Risk Warnings
        report += f"\n## RISK WARNINGS\n"
        report += f"⚠️ This analysis is for informational purposes only\n"
        report += f"⚠️ Always do your own research before trading\n"
        report += f"⚠️ Past performance does not guarantee future results\n"
        report += f"⚠️ Consider consulting a financial advisor\n"
        
        return report
    
    def run_comprehensive_analysis(self, symbols: List[str] = None, save_to_file: bool = True) -> Dict:
        """Run complete comprehensive market analysis"""
        logger.info("Starting comprehensive market analysis...")
        
        try:
            # Run technical analysis
            technical_data = self.run_technical_analysis(symbols)
            
            # Run sentiment analysis
            sentiment_data = self.run_sentiment_analysis()
            
            # Generate comprehensive report
            comprehensive_report = self.generate_comprehensive_report(technical_data, sentiment_data)
            
            # Save to file if requested
            filename = None
            if save_to_file:
                from utils.paths import resolve_output_path
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"comprehensive_market_analysis_{timestamp}.txt"
                filepath = resolve_output_path(filename)
                try:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(comprehensive_report)
                    logger.info(f"Comprehensive report saved to: {filepath}")
                except Exception as e:
                    logger.error(f"Error saving report: {e}")
            
            return {
                'technical_data': technical_data,
                'sentiment_data': sentiment_data,
                'comprehensive_report': comprehensive_report,
                'filename': str(filepath) if save_to_file else None
            }
            
        except Exception as e:
            logger.error(f"Error in comprehensive analysis: {e}")
            raise

def main():
    """Main function to run comprehensive analysis"""
    analyzer = ComprehensiveMarketAnalyzer()
    
    try:
        print("🔍 Starting Comprehensive Market Analysis...")
        print("This will combine technical analysis and sentiment analysis...\n")
        
        # Define symbols to analyze
        symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT']
        
        results = analyzer.run_comprehensive_analysis(symbols, save_to_file=True)
        
        print("✅ Comprehensive Analysis Complete!")
        print(f"📊 Technical Analysis: {len(results['technical_data'])} symbols")
        print(f"📰 Sentiment Analysis: {results['sentiment_data']['summary']['total_items_analyzed']} items")
        
        if results['filename']:
            print(f"📄 Full Report: {results['filename']}")
        
        # Display summary
        print("\n" + "="*60)
        print(results['comprehensive_report'])
        
    except Exception as e:
        logger.error(f"Error in main analysis: {e}")
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
