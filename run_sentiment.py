#!/usr/bin/env python3
"""
Launcher script for sentiment analysis
Run from the root directory
"""

import sys
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

from sentiment.generate_sentiment_report import main

if __name__ == "__main__":
    main()

