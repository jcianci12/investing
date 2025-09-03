#!/usr/bin/env python3
"""
Simple Market Sentiment Report Generator
Generates clean, LLM-friendly market sentiment reports
"""

import argparse
import sys
from datetime import datetime
from .market_sentiment_enhanced import EnhancedMarketSentimentAnalyzer

def generate_sentiment_report(output_file: str = None, display: bool = True):
    """Generate a market sentiment report"""
    
    print("🔍 Generating Market Sentiment Report...")
    print("Fetching data from news sources and social media...\n")
    
    try:
        # Initialize analyzer
        analyzer = EnhancedMarketSentimentAnalyzer()
        
        # Run analysis
        results = analyzer.run_full_analysis(save_to_file=False)
        
        # Get the formatted output
        report = results['llm_output']
        
        # Save to file if specified
        if output_file:
            from utils.paths import resolve_output_path
            filepath = resolve_output_path(output_file)
            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(report)
                print(f"✅ Report saved to: {filepath}")
            except Exception as e:
                print(f"❌ Error saving to file: {e}")
        
        # Display if requested
        if display:
            print("\n" + "="*60)
            print(report)
        
        return results
        
    except Exception as e:
        print(f"❌ Error generating report: {e}")
        return None

def main():
    """Main function with command line interface"""
    parser = argparse.ArgumentParser(description='Generate Market Sentiment Report')
    parser.add_argument('-o', '--output', help='Output file path')
    parser.add_argument('--no-display', action='store_true', help='Do not display report on screen')
    
    args = parser.parse_args()
    
    # Generate report
    results = generate_sentiment_report(
        output_file=args.output,
        display=not args.no_display
    )
    
    if results:
        print(f"\n✅ Report generation complete!")
        print(f"📊 Overall Sentiment: {results['summary']['overall_sentiment'].upper()}")
        print(f"📰 Articles Analyzed: {len(results['articles'])}")
        print(f"💬 Social Posts: {len(results['posts'])}")
        
        if args.output:
            print(f"📄 Report saved to: {args.output}")
    else:
        print("❌ Report generation failed")
        sys.exit(1)

if __name__ == "__main__":
    main()

