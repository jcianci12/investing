# Investing Analysis Tool

A robust Python tool for checking Binance account status, analyzing cryptocurrency market data, and monitoring market sentiment to make educated investment decisions.

## Features

- **Account Management**: Check Binance account status, balances, and trading permissions
- **Market Analysis**: Analyze historical price data with technical indicators
- **Technical Analysis**: Calculate moving averages, MACD, RSI, Bollinger Bands, and more
- **Trading Signals**: Generate buy/sell signals based on technical analysis
- **Risk Metrics**: Calculate volatility, Sharpe ratio, maximum drawdown, and VaR
- **Market Sentiment**: Real-time sentiment analysis from news sources and social media
- **Interactive Mode**: User-friendly command-line interface
- **Report Generation**: Save analysis results to files
- **LLM Integration**: Clean, formatted output perfect for AI analysis

## Installation

1. **Clone or download the project files**

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys**:
   - Your Binance API keys are already configured in `config.py`
   - For production use, consider using environment variables

## Quick Start

### Check Account Status
```bash
python main.py --account
```

### Analyze Top 5 Cryptocurrencies
```bash
python main.py --analyze
```

### Generate Market Sentiment Report
```bash
python generate_sentiment_report.py
```

### Comprehensive Market Analysis
```bash
python comprehensive_market_analysis.py
```

### Interactive Mode
```bash
python main.py --interactive
```

## Usage Examples

### Command Line Interface

**Check your Binance account:**
```bash
python main.py --account
```

**Analyze Bitcoin with custom timeframe:**
```bash
python main.py --analyze BTCUSDT --timeframe 4h --limit 200
```

**Generate and save a sentiment report:**
```bash
python generate_sentiment_report.py -o my_sentiment_report.txt
```

**Generate comprehensive analysis:**
```bash
python comprehensive_market_analysis.py
```

### Interactive Mode Commands

Once in interactive mode, use these commands:
- `account` or `acc` - Check account status
- `analyze` or `market` - Analyze market data
- `report` - Generate analysis report
- `help` - Show available commands
- `quit` - Exit the tool

## Market Sentiment Analysis

The tool now includes comprehensive sentiment analysis capabilities:

### News Sources
- **Crypto News**: CoinDesk, Cointelegraph, Bitcoin.com, Decrypt, The Block
- **Financial News**: Reuters, Bloomberg, CNBC
- **Social Media**: Reddit (r/cryptocurrency, r/bitcoin, r/ethereum)

### Sentiment Features
- **Real-time Analysis**: Fetches latest news and social media posts
- **Keyword-based Sentiment**: Analyzes positive, negative, and neutral keywords
- **Confidence Scoring**: Provides confidence levels for sentiment analysis
- **Clean Output**: HTML-free, LLM-friendly formatting
- **Trading Recommendations**: Actionable insights based on sentiment

### Sentiment Commands
```bash
# Basic sentiment report
python market_sentiment.py

# Enhanced sentiment report
python market_sentiment_enhanced.py

# Simple sentiment generator
python generate_sentiment_report.py

# Comprehensive analysis (technical + sentiment)
python comprehensive_market_analysis.py
```

## Technical Indicators

The tool calculates the following technical indicators:

- **Moving Averages**: SMA (20, 50, 200), EMA (12, 26)
- **MACD**: Moving Average Convergence Divergence with signal line
- **RSI**: Relative Strength Index (14-period)
- **Bollinger Bands**: 20-period with 2 standard deviations
- **Volume Analysis**: Volume SMA and volume ratio

## Trading Signals

The tool generates trading signals based on:

- **Trend Analysis**: Moving average alignments
- **Momentum**: MACD crossovers
- **Oversold/Overbought**: RSI levels
- **Volatility**: Bollinger Band breakouts
- **Volume Confirmation**: High volume periods

## Risk Metrics

- **Volatility**: Annualized standard deviation of returns
- **Sharpe Ratio**: Risk-adjusted return measure
- **Maximum Drawdown**: Largest peak-to-trough decline
- **Value at Risk (VaR)**: 95% confidence interval
- **Price Range**: Historical min/max and current price

## Supported Cryptocurrencies

By default, the tool analyzes these top cryptocurrencies:
- BTCUSDT (Bitcoin)
- ETHUSDT (Ethereum)
- BNBUSDT (Binance Coin)
- ADAUSDT (Cardano)
- SOLUSDT (Solana)
- DOTUSDT (Polkadot)
- LINKUSDT (Chainlink)
- MATICUSDT (Polygon)
- AVAXUSDT (Avalanche)
- UNIUSDT (Uniswap)

## File Structure

```
investing/
├── main.py                           # Main script and CLI interface
├── binance_client.py                 # Binance API client
├── data_analyzer.py                  # Technical analysis and signals
├── market_sentiment.py               # Basic sentiment analyzer
├── market_sentiment_enhanced.py      # Enhanced sentiment analyzer
├── comprehensive_market_analysis.py  # Combined technical + sentiment analysis
├── generate_sentiment_report.py      # Simple sentiment report generator
├── config.py                         # Configuration and API keys
├── requirements.txt                  # Python dependencies
├── README.md                        # This file
├── apikey                           # API credentials (keep secure!)
└── .gitignore                       # Git ignore file
```

## Sentiment Analysis Output

The sentiment analysis generates clean, structured reports perfect for LLM consumption:

```
# MARKET SENTIMENT ANALYSIS REPORT
Generated: 2025-08-28 16:30:36
Total Sources: 18 articles + 21 social posts

## OVERALL SENTIMENT: NEUTRAL (MIXED)
- Positive: 20.5% (8 items)
- Negative: 17.9% (7 items)
- Neutral: 61.5% (24 items)

## TOP NEWS ARTICLES
1. 🟢 Investment advisers 'dominating' with $18.3B in Bitcoin, Ether ETFs
   Source: cointelegraph.com | Sentiment: positive (confidence: 1.0)
   Summary: Crypto analysts told Cointelegraph that investment advisers...

## MARKET IMPLICATIONS
🟡 Overall market sentiment is NEUTRAL (MIXED). This suggests:
- Sideways price movement and consolidation
- Mixed market signals and indecision
- Balanced news flow with no clear direction

## TRADING RECOMMENDATIONS
🟡 Consider:
- Range trading strategies
- Waiting for clear direction
- Monitoring key support/resistance levels
```

## Security Notes

- **Never commit API keys to version control**
- **Use environment variables for production**
- **Consider using testnet for development**
- **Monitor API usage to avoid rate limits**

## Error Handling

The tool includes comprehensive error handling for:
- API connection issues
- Invalid symbols or timeframes
- Insufficient data for analysis
- Rate limiting
- Authentication errors
- Network timeouts

## Logging

All operations are logged to:
- Console output
- `investing_tool.log` file

## Dependencies

- `python-binance`: Official Binance API client
- `pandas`: Data manipulation and analysis
- `numpy`: Numerical computations
- `requests`: HTTP requests
- `python-dotenv`: Environment variable management
- `ccxt`: Additional exchange support
- `yfinance`: Yahoo Finance data (alternative data source)
- `plotly`: Interactive charts (for future use)
- `dash`: Web dashboard (for future use)
- `beautifulsoup4`: HTML parsing for sentiment analysis
- `feedparser`: RSS feed parsing

## Future Enhancements

- Web dashboard interface
- Real-time price alerts
- Portfolio tracking
- Backtesting capabilities
- Machine learning predictions
- Multiple exchange support
- Advanced sentiment analysis with NLP
- Social media trend analysis
- News impact scoring

## Troubleshooting

**Common Issues:**

1. **API Key Error**: Verify your API keys in `config.py`
2. **Rate Limit**: Wait between requests or reduce analysis frequency
3. **Symbol Not Found**: Check if the symbol exists on Binance
4. **Insufficient Data**: Increase the `--limit` parameter
5. **Sentiment Analysis Errors**: Check internet connection and RSS feed availability

**Getting Help:**
- Check the log file for detailed error messages
- Verify your internet connection
- Ensure your Binance account is active
- Test individual components separately

## Disclaimer

This tool is for educational and informational purposes only. It does not constitute financial advice. Always do your own research and consider consulting with a financial advisor before making investment decisions. Cryptocurrency trading involves significant risk and may not be suitable for all investors.

## License

This project is open source and available under the MIT License.
