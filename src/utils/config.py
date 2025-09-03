import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Binance API Configuration
    BINANCE_API_KEY = os.getenv('BINANCE_API_KEY', 'Es9bk5FLMJynV51RsM8Rr0ualrp4J8pCZJoNkZ2QrrTvX1Tb642cdgsREYogC5pm')
    BINANCE_SECRET_KEY = os.getenv('BINANCE_SECRET_KEY', 'LRRTS99Jyln2LanDHlrUdXB3OQgSewhc0vpepPSmAWgDZnMHr8GsL6bx1wXEhdEd')
    
    # API endpoints
    BINANCE_API_URL = 'https://api.binance.com'
    BINANCE_TESTNET = False  # Set to True for testing
    
    # Data collection settings
    DEFAULT_TIMEFRAME = '1d'  # 1 day candles
    DEFAULT_LIMIT = 100  # Number of candles to fetch
    
    # Supported symbols for analysis
    SUPPORTED_SYMBOLS = [
        'BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT', 'SOLUSDT',
        'DOTUSDT', 'LINKUSDT', 'MATICUSDT', 'AVAXUSDT', 'UNIUSDT'
    ]

