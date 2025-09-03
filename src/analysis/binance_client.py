from binance.client import Client
from binance.exceptions import BinanceAPIException
import pandas as pd
from datetime import datetime
import logging
from src.utils.config import Config

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BinanceClient:
    def __init__(self):
        """Initialize Binance client with API credentials"""
        try:
            self.client = Client(Config.BINANCE_API_KEY, Config.BINANCE_SECRET_KEY)
            if Config.BINANCE_TESTNET:
                self.client.API_URL = 'https://testnet.binance.vision/api'
            logger.info("Binance client initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Binance client: {e}")
            raise
    
    def check_account_status(self):
        """Check account status and return key information"""
        try:
            # Get account information
            account_info = self.client.get_account()
            
            # Get account balances (non-zero only)
            balances = []
            for balance in account_info['balances']:
                if float(balance['free']) > 0 or float(balance['locked']) > 0:
                    balances.append({
                        'asset': balance['asset'],
                        'free': float(balance['free']),
                        'locked': float(balance['locked']),
                        'total': float(balance['free']) + float(balance['locked'])
                    })
            
            # Get trading status
            trading_status = self.client.get_account_status()
            
            return {
                'status': 'active',
                'account_type': account_info.get('accountType', 'unknown'),
                'permissions': account_info.get('permissions', []),
                'balances': balances,
                'trading_status': trading_status,
                'timestamp': datetime.now().isoformat()
            }
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e}")
            return {'status': 'error', 'message': str(e)}
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def get_symbol_price(self, symbol):
        """Get current price for a specific symbol"""
        try:
            ticker = self.client.get_symbol_ticker(symbol=symbol)
            return {
                'symbol': symbol,
                'price': float(ticker['price']),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"Error getting price for {symbol}: {e}")
            return None
    
    def get_historical_data(self, symbol, interval='1d', limit=100):
        """Get historical kline/candlestick data"""
        try:
            klines = self.client.get_klines(
                symbol=symbol,
                interval=interval,
                limit=limit
            )
            
            # Convert to pandas DataFrame
            df = pd.DataFrame(klines, columns=[
                'timestamp', 'open', 'high', 'low', 'close', 'volume',
                'close_time', 'quote_asset_volume', 'number_of_trades',
                'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume', 'ignore'
            ])
            
            # Convert timestamp to datetime
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            
            # Convert price columns to float
            price_columns = ['open', 'high', 'low', 'close', 'volume']
            for col in price_columns:
                df[col] = df[col].astype(float)
            
            return df
            
        except Exception as e:
            logger.error(f"Error getting historical data for {symbol}: {e}")
            return None
    
    def get_market_overview(self):
        """Get overview of supported markets"""
        try:
            overview = {}
            for symbol in Config.SUPPORTED_SYMBOLS:
                price_info = self.get_symbol_price(symbol)
                if price_info:
                    overview[symbol] = price_info
            
            return overview
        except Exception as e:
            logger.error(f"Error getting market overview: {e}")
            return {}

if __name__ == "__main__":
    client = BinanceClient()
    
    # Get account status
    print("\nChecking account status...")
    status = client.check_account_status()
    print("\nAccount Status:")
    print(status)
    
    # Get market overview
    print("\nFetching market overview...")
    overview = client.get_market_overview()
    print("\nMarket Overview:")
    print(overview)

