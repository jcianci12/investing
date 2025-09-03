#!/usr/bin/env python3
"""
Main script for the Investing Analysis Tool
Provides command-line interface for checking account status and analyzing market data
"""

import argparse
import json
import logging
from datetime import datetime
import sys
from pathlib import Path

from analysis.binance_client import BinanceClient
from analysis.data_analyzer import DataAnalyzer
from utils.config import Config

# Set up logging
from utils.paths import get_logs_dir
logs_dir = get_logs_dir()
log_file = logs_dir / 'investing_tool.log'

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class InvestingTool:
    def __init__(self):
        """Initialize the investing tool"""
        try:
            self.binance_client = BinanceClient()
            self.data_analyzer = DataAnalyzer()
            logger.info("Investing tool initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize investing tool: {e}")
            raise
    
    def check_account(self):
        """Check and display account status"""
        print("\n=== ACCOUNT STATUS CHECK ===")
        try:
            account_status = self.binance_client.check_account_status()
            
            if account_status['status'] == 'active':
                print(f"✅ Account Status: {account_status['status'].upper()}")
                print(f"Account Type: {account_status['account_type']}")
                print(f"Permissions: {', '.join(account_status['permissions'])}")
                
                if account_status['balances']:
                    print("\n💰 Account Balances:")
                    total_usdt_value = 0
                    for balance in account_status['balances']:
                        print(f"  {balance['asset']}: {balance['total']:.8f} (Free: {balance['free']:.8f}, Locked: {balance['locked']:.8f})")
                        
                        # Try to get USDT value for non-USDT assets
                        if balance['asset'] != 'USDT' and balance['total'] > 0:
                            try:
                                price_info = self.binance_client.get_symbol_price(f"{balance['asset']}USDT")
                                if price_info:
                                    usdt_value = balance['total'] * price_info['price']
                                    total_usdt_value += usdt_value
                                    print(f"    ≈ {usdt_value:.2f} USDT")
                            except:
                                pass
                    
                    # Add USDT balance
                    usdt_balance = next((b['total'] for b in account_status['balances'] if b['asset'] == 'USDT'), 0)
                    total_usdt_value += usdt_balance
                    print(f"\n💵 Total Portfolio Value: ≈ {total_usdt_value:.2f} USDT")
                else:
                    print("💰 No balances found")
                
                print(f"\n📊 Trading Status: {account_status['trading_status']}")
                print(f"⏰ Last Updated: {account_status['timestamp']}")
                
            else:
                print(f"❌ Account Status: {account_status['status']}")
                print(f"Error: {account_status.get('message', 'Unknown error')}")
                
        except Exception as e:
            logger.error(f"Error checking account: {e}")
            print(f"❌ Error checking account: {e}")
    
    def analyze_markets(self, symbols=None, timeframe='1d', limit=100):
        """Analyze market data for specified symbols"""
        print(f"\n=== MARKET ANALYSIS ===")
        print(f"Timeframe: {timeframe}, Data Points: {limit}")
        
        if symbols is None:
            symbols = Config.SUPPORTED_SYMBOLS[:5]  # Analyze top 5 by default
        
        market_data = {}
        
        for symbol in symbols:
            print(f"\n📈 Analyzing {symbol}...")
            try:
                # Get historical data
                df = self.binance_client.get_historical_data(symbol, timeframe, limit)
                if df is not None and not df.empty:
                    # Calculate technical indicators
                    df_with_indicators = self.data_analyzer.calculate_technical_indicators(df)
                    
                    # Generate trading signals
                    signals = self.data_analyzer.generate_trading_signals(df_with_indicators)
                    
                    # Calculate risk metrics
                    risk_metrics = self.data_analyzer.calculate_risk_metrics(df_with_indicators)
                    
                    # Get current price
                    current_price = self.binance_client.get_symbol_price(symbol)
                    
                    market_data[symbol] = {
                        'current_price': current_price,
                        'analysis': {
                            'signals': signals,
                            'summary': signals.get('summary', {}) if isinstance(signals, dict) else {},
                            'risk_metrics': risk_metrics,
                            'data_points': len(df)
                        }
                    }
                    
                    # Display summary
                    if current_price:
                        print(f"  💰 Current Price: ${current_price['price']:,.4f}")
                    
                    if signals and 'summary' in signals:
                        sentiment = signals['summary'].get('overall_sentiment', 'neutral')
                        emoji = "🟢" if sentiment == 'bullish' else "🔴" if sentiment == 'bearish' else "🟡"
                        print(f"  {emoji} Sentiment: {sentiment.upper()}")
                        print(f"  📊 Signals: {signals['summary'].get('total_signals', 0)} total")
                    
                    if risk_metrics:
                        volatility = risk_metrics.get('volatility', 0)
                        print(f"  📈 Volatility: {volatility:.2%}")
                        
                        sharpe = risk_metrics.get('sharpe_ratio', 0)
                        if sharpe > 1:
                            print(f"  ⭐ Sharpe Ratio: {sharpe:.2f} (Good)")
                        elif sharpe > 0:
                            print(f"  📊 Sharpe Ratio: {sharpe:.2f} (Acceptable)")
                        else:
                            print(f"  ⚠️ Sharpe Ratio: {sharpe:.2f} (Poor)")
                    
                else:
                    print(f"  ❌ No data available for {symbol}")
                    
            except Exception as e:
                logger.error(f"Error analyzing {symbol}: {e}")
                print(f"  ❌ Error analyzing {symbol}: {e}")
        
        return market_data
    
    def generate_report(self, market_data, output_file=None):
        """Generate and optionally save a market report"""
        if not market_data:
            print("❌ No market data to generate report from")
            return
        
        report = self.data_analyzer.generate_market_report(market_data)
        
        if output_file:
            try:
                with open(output_file, 'w') as f:
                    f.write(report)
                print(f"\n📄 Report saved to: {output_file}")
            except Exception as e:
                logger.error(f"Error saving report: {e}")
                print(f"❌ Error saving report: {e}")
        else:
            print("\n" + report)
    
    def interactive_mode(self):
        """Run the tool in interactive mode"""
        print("\n🚀 Welcome to the Investing Analysis Tool!")
        print("Type 'help' for available commands, 'quit' to exit")
        
        while True:
            try:
                command = input("\n> ").strip().lower()
                
                if command in ['quit', 'exit', 'q']:
                    print("👋 Goodbye!")
                    break
                elif command in ['help', 'h']:
                    self._show_help()
                elif command in ['account', 'acc', 'a']:
                    self.check_account()
                elif command in ['analyze', 'market', 'm']:
                    try:
                        symbols = input("Enter symbols to analyze (comma-separated, or press Enter for default): ").strip()
                        if symbols:
                            symbol_list = [s.strip().upper() for s in symbols.split(',')]
                        else:
                            symbol_list = None
                        
                        timeframe = input("Enter timeframe (1m, 5m, 15m, 1h, 4h, 1d, 1w) [default: 1d]: ").strip() or '1d'
                        limit = input("Enter number of data points [default: 100]: ").strip()
                        limit = int(limit) if limit.isdigit() else 100
                        
                        market_data = self.analyze_markets(symbol_list, timeframe, limit)
                        
                        save_report = input("Save report to file? (y/n): ").strip().lower()
                        if save_report in ['y', 'yes']:
                            filename = input("Enter filename [default: market_report.txt]: ").strip() or 'market_report.txt'
                            self.generate_report(market_data, filename)
                        else:
                            self.generate_report(market_data)
                    except (EOFError, KeyboardInterrupt):
                        print("\n⚠️ Input interrupted. Returning to main menu.")
                        continue
                
                elif command in ['report', 'r']:
                    print("❌ No market data available. Run 'analyze' first.")
                
                else:
                    print(f"❌ Unknown command: {command}")
                    print("Type 'help' for available commands")
                    
            except (EOFError, KeyboardInterrupt):
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                logger.error(f"Error in interactive mode: {e}")
                print(f"❌ Error: {e}")
                print("Type 'help' for available commands or 'quit' to exit")
    
    def _show_help(self):
        """Show available commands"""
        print("\n📚 Available Commands:")
        print("  account (acc, a)  - Check account status and balances")
        print("  analyze (market, m) - Analyze market data for symbols")
        print("  report (r)        - Generate market analysis report")
        print("  help (h)          - Show this help message")
        print("  quit (exit, q)    - Exit the tool")

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description='Investing Analysis Tool')
    parser.add_argument('--account', action='store_true', help='Check account status')
    parser.add_argument('--analyze', nargs='*', help='Analyze specific symbols (default: top 5)')
    parser.add_argument('--timeframe', default='1d', help='Timeframe for analysis (default: 1d)')
    parser.add_argument('--limit', type=int, default=100, help='Number of data points (default: 100)')
    parser.add_argument('--report', help='Save report to file')
    parser.add_argument('--interactive', '-i', action='store_true', help='Run in interactive mode')
    
    args = parser.parse_args()
    
    try:
        tool = InvestingTool()
        
        if args.interactive:
            tool.interactive_mode()
        elif args.account:
            tool.check_account()
        elif args.analyze is not None:
            symbols = args.analyze if args.analyze else None
            market_data = tool.analyze_markets(symbols, args.timeframe, args.limit)
            if args.report:
                tool.generate_report(market_data, args.report)
            else:
                tool.generate_report(market_data)
        else:
            # Default: show help and run interactive mode
            parser.print_help()
            print("\n" + "="*50)
            tool.interactive_mode()
            
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"❌ Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
