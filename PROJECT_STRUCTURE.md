# Project Structure Overview

## 📁 **Organized File Structure**

```
investing/
├── 📁 src/                           # Source code organized by functionality
│   ├── 📁 analysis/                  # Technical analysis modules
│   │   ├── __init__.py
│   │   ├── binance_client.py         # Binance API client
│   │   └── data_analyzer.py          # Technical indicators & signals
│   │
│   ├── 📁 sentiment/                 # Market sentiment analysis
│   │   ├── __init__.py
│   │   ├── market_sentiment.py       # Basic sentiment analyzer
│   │   ├── market_sentiment_enhanced.py  # Enhanced with HTML cleaning
│   │   └── generate_sentiment_report.py  # Simple report generator
│   │
│   ├── 📁 utils/                     # Utility functions & config
│   │   ├── __init__.py
│   │   ├── config.py                 # Configuration & API keys
│   │   └── paths.py                  # Path management & data/logs dirs
│   │
│   ├── __init__.py
│   ├── main.py                       # Main investing tool CLI
│   └── comprehensive_market_analysis.py  # Combined analysis tool
│
├── 📁 data/                          # Daily data storage (YYYY-MM-DD)
│   ├── .gitkeep                      # Track directory in git
│   └── 2025-08-29/                  # Today's data
│       ├── test_fixed_paths.txt
│       ├── comprehensive_market_analysis_20250829_114832.txt
│       └── test_sentiment.txt
│
├── 📁 logs/                          # Application logs
│   ├── .gitkeep                      # Track directory in git
│   └── investing_tool.log            # Main tool logs
│
├── 🚀 run_sentiment.py               # Launcher: Sentiment analysis
├── 🚀 run_comprehensive.py           # Launcher: Comprehensive analysis
├── 🚀 run_main.py                    # Launcher: Main investing tool
├── 📋 requirements.txt               # Python dependencies
├── 📖 README.md                      # Main documentation
├── 📋 SENTIMENT_ANALYSIS_SUMMARY.md  # Sentiment analysis docs
├── 📋 PROJECT_STRUCTURE.md           # This file
├── 📋 plan.md                        # Original project plan
└── 🔒 .gitignore                     # Git ignore rules
```

## 🚀 **Quick Start Commands**

### **From Root Directory (Recommended)**
```bash
# Market Sentiment Analysis
python run_sentiment.py -o my_report.txt

# Comprehensive Market Analysis
python run_comprehensive.py

# Main Investing Tool
python run_main.py --account
python run_main.py --analyze BTCUSDT
python run_main.py --interactive
```

### **From src/ Directory (Advanced)**
```bash
cd src

# Sentiment Analysis
python -m sentiment.generate_sentiment_report -o report.txt

# Comprehensive Analysis
python comprehensive_market_analysis.py

# Main Tool
python main.py --account
```

## 📊 **Data Organization**

### **Daily Data Storage**
- **Location**: `data/YYYY-MM-DD/`
- **Automatic**: Created on first use each day
- **Examples**:
  - `data/2025-08-29/sentiment_report.txt`
  - `data/2025-08-29/comprehensive_analysis.txt`
  - `data/2025-08-29/technical_analysis.txt`

### **Log Files**
- **Location**: `logs/`
- **Files**: `investing_tool.log`, etc.
- **Rotation**: Manual cleanup recommended

## 🔧 **Key Benefits of New Structure**

1. **Logical Organization**: Code grouped by functionality
2. **Easy Maintenance**: Clear separation of concerns
3. **Simple Launchers**: Run tools from root directory
4. **Automatic Data Organization**: Daily folders created automatically
5. **Clean Imports**: Proper Python package structure
6. **Easy Deployment**: Can be packaged or deployed as modules

## 📝 **File Purposes**

### **Analysis Module**
- `binance_client.py`: API interactions, account status
- `data_analyzer.py`: Technical indicators, trading signals

### **Sentiment Module**
- `market_sentiment.py`: Basic news/social sentiment
- `market_sentiment_enhanced.py`: Clean HTML-free output
- `generate_sentiment_report.py`: Simple report generation

### **Utility Module**
- `config.py`: API keys, settings, supported symbols
- `paths.py`: Data/logs directory management

### **Main Tools**
- `main.py`: Complete investing tool with CLI
- `comprehensive_market_analysis.py`: Technical + sentiment combined

## 🎯 **Usage Patterns**

### **Daily Sentiment Check**
```bash
python run_sentiment.py -o daily_sentiment.txt
# Saves to: data/2025-08-29/daily_sentiment.txt
```

### **Portfolio Analysis**
```bash
python run_main.py --account
python run_main.py --analyze BTCUSDT ETHUSDT
```

### **Full Market Overview**
```bash
python run_comprehensive.py
# Saves to: data/2025-08-29/comprehensive_analysis_*.txt
```

## 🔒 **Security & Privacy**

- **API Keys**: Stored in `src/utils/config.py`
- **Data Files**: Ignored by git (`.gitignore`)
- **Logs**: Stored locally, not shared
- **Reports**: Generated locally, can be shared safely

---

**The project is now well-organized and ready for production use!** 🚀

