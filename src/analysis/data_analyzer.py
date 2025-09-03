import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

class DataAnalyzer:
    """Class for analyzing financial data and providing investment insights"""
    
    def __init__(self):
        self.analysis_results = {}
    
    def calculate_technical_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate common technical indicators"""
        try:
            # Make a copy to avoid modifying original data
            df_indicators = df.copy()
            
            # Simple Moving Averages
            df_indicators['SMA_20'] = df_indicators['close'].rolling(window=20).mean()
            df_indicators['SMA_50'] = df_indicators['close'].rolling(window=50).mean()
            df_indicators['SMA_200'] = df_indicators['close'].rolling(window=200).mean()
            
            # Exponential Moving Averages
            df_indicators['EMA_12'] = df_indicators['close'].ewm(span=12).mean()
            df_indicators['EMA_26'] = df_indicators['close'].ewm(span=26).mean()
            
            # MACD
            df_indicators['MACD'] = df_indicators['EMA_12'] - df_indicators['EMA_26']
            df_indicators['MACD_signal'] = df_indicators['MACD'].ewm(span=9).mean()
            df_indicators['MACD_histogram'] = df_indicators['MACD'] - df_indicators['MACD_signal']
            
            # RSI (Relative Strength Index)
            delta = df_indicators['close'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            df_indicators['RSI'] = 100 - (100 / (1 + rs))
            
            # Bollinger Bands
            df_indicators['BB_middle'] = df_indicators['close'].rolling(window=20).mean()
            bb_std = df_indicators['close'].rolling(window=20).std()
            df_indicators['BB_upper'] = df_indicators['BB_middle'] + (bb_std * 2)
            df_indicators['BB_lower'] = df_indicators['BB_middle'] - (bb_std * 2)
            
            # Volume indicators
            df_indicators['volume_SMA'] = df_indicators['volume'].rolling(window=20).mean()
            df_indicators['volume_ratio'] = df_indicators['volume'] / df_indicators['volume_SMA']
            
            return df_indicators
            
        except Exception as e:
            logger.error(f"Error calculating technical indicators: {e}")
            return df
    
    def generate_trading_signals(self, df: pd.DataFrame) -> Dict:
        """Generate trading signals based on technical analysis"""
        try:
            signals = {
                'symbol': 'Unknown',
                'timestamp': datetime.now().isoformat(),
                'signals': [],
                'summary': {}
            }
            
            if df.empty or len(df) < 50:
                return signals
            
            # Get latest data
            latest = df.iloc[-1]
            prev = df.iloc[-2] if len(df) > 1 else latest
            
            # Trend signals
            if latest['SMA_20'] > latest['SMA_50'] > latest['SMA_200']:
                signals['signals'].append({
                    'type': 'trend',
                    'signal': 'bullish',
                    'strength': 'strong',
                    'description': 'All moving averages aligned bullish'
                })
            elif latest['SMA_20'] < latest['SMA_50'] < latest['SMA_200']:
                signals['signals'].append({
                    'type': 'trend',
                    'signal': 'bearish',
                    'strength': 'strong',
                    'description': 'All moving averages aligned bearish'
                })
            
            # MACD signals
            if latest['MACD'] > latest['MACD_signal'] and prev['MACD'] <= prev['MACD_signal']:
                signals['signals'].append({
                    'type': 'momentum',
                    'signal': 'buy',
                    'strength': 'medium',
                    'description': 'MACD crossed above signal line (bullish)'
                })
            elif latest['MACD'] < latest['MACD_signal'] and prev['MACD'] >= prev['MACD_signal']:
                signals['signals'].append({
                    'type': 'momentum',
                    'signal': 'sell',
                    'strength': 'medium',
                    'description': 'MACD crossed below signal line (bearish)'
                })
            
            # RSI signals
            if latest['RSI'] < 30:
                signals['signals'].append({
                    'type': 'oversold',
                    'signal': 'buy',
                    'strength': 'strong',
                    'description': 'RSI indicates oversold conditions'
                })
            elif latest['RSI'] > 70:
                signals['signals'].append({
                    'type': 'overbought',
                    'signal': 'sell',
                    'strength': 'strong',
                    'description': 'RSI indicates overbought conditions'
                })
            
            # Bollinger Bands signals
            if latest['close'] < latest['BB_lower']:
                signals['signals'].append({
                    'type': 'volatility',
                    'signal': 'buy',
                    'strength': 'medium',
                    'description': 'Price below lower Bollinger Band'
                })
            elif latest['close'] > latest['BB_upper']:
                signals['signals'].append({
                    'type': 'volatility',
                    'signal': 'sell',
                    'strength': 'medium',
                    'description': 'Price above upper Bollinger Band'
                })
            
            # Volume confirmation
            if latest['volume_ratio'] > 1.5:
                signals['signals'].append({
                    'type': 'volume',
                    'signal': 'confirm',
                    'strength': 'high',
                    'description': 'High volume confirms price movement'
                })
            
            # Generate summary
            buy_signals = len([s for s in signals['signals'] if s['signal'] == 'buy'])
            sell_signals = len([s for s in signals['signals'] if s['signal'] == 'sell'])
            
            signals['summary'] = {
                'total_signals': len(signals['signals']),
                'buy_signals': buy_signals,
                'sell_signals': sell_signals,
                'overall_sentiment': 'neutral'
            }
            
            if buy_signals > sell_signals:
                signals['summary']['overall_sentiment'] = 'bullish'
            elif sell_signals > buy_signals:
                signals['summary']['overall_sentiment'] = 'bearish'
            
            return signals
            
        except Exception as e:
            logger.error(f"Error generating trading signals: {e}")
            return {'error': str(e)}
    
    def calculate_risk_metrics(self, df: pd.DataFrame) -> Dict:
        """Calculate risk metrics for the asset"""
        try:
            if df.empty:
                return {}
            
            # Calculate returns
            df['returns'] = df['close'].pct_change()
            
            # Risk metrics
            risk_metrics = {
                'volatility': df['returns'].std() * np.sqrt(252),  # Annualized volatility
                'max_drawdown': self._calculate_max_drawdown(df['close']),
                'sharpe_ratio': self._calculate_sharpe_ratio(df['returns']),
                'var_95': df['returns'].quantile(0.05),  # 95% VaR
                'avg_return': df['returns'].mean() * 252,  # Annualized return
                'price_range': {
                    'min': df['close'].min(),
                    'max': df['close'].max(),
                    'current': df['close'].iloc[-1]
                }
            }
            
            return risk_metrics
            
        except Exception as e:
            logger.error(f"Error calculating risk metrics: {e}")
            return {}
    
    def _calculate_max_drawdown(self, prices: pd.Series) -> float:
        """Calculate maximum drawdown"""
        try:
            peak = prices.expanding(min_periods=1).max()
            drawdown = (prices - peak) / peak
            return drawdown.min()
        except:
            return 0.0
    
    def _calculate_sharpe_ratio(self, returns: pd.Series, risk_free_rate: float = 0.02) -> float:
        """Calculate Sharpe ratio"""
        try:
            excess_returns = returns - risk_free_rate/252
            if returns.std() == 0:
                return 0.0
            return np.sqrt(252) * excess_returns.mean() / returns.std()
        except:
            return 0.0
    
    def generate_market_report(self, market_data: Dict) -> str:
        """Generate a human-readable market report"""
        try:
            report = "=== MARKET ANALYSIS REPORT ===\n"
            report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
            
            for symbol, data in market_data.items():
                if 'analysis' in data and data['analysis']:
                    analysis = data['analysis']
                    report += f"--- {symbol} ---\n"
                    
                    if 'signals' in analysis and analysis['signals']:
                        signals = analysis['signals']
                        if isinstance(signals, dict) and 'signals' in signals:
                            signal_list = signals['signals']
                            if isinstance(signal_list, list) and signal_list:
                                report += f"Trading Signals: {len(signal_list)} found\n"
                                for signal in signal_list[:3]:  # Show top 3 signals
                                    if isinstance(signal, dict) and 'type' in signal and 'signal' in signal and 'description' in signal:
                                        report += f"  • {signal['type'].title()}: {signal['signal'].upper()} - {signal['description']}\n"
                            else:
                                report += "Trading Signals: No signals generated\n"
                        elif isinstance(signals, list) and signals:
                            report += f"Trading Signals: {len(signals)} found\n"
                            for signal in signals[:3]:  # Show top 3 signals
                                if isinstance(signal, dict) and 'type' in signal and 'signal' in signal and 'description' in signal:
                                    report += f"  • {signal['type'].title()}: {signal['signal'].upper()} - {signal['description']}\n"
                        else:
                            report += "Trading Signals: No signals generated\n"
                    
                    if 'summary' in analysis and analysis['summary']:
                        summary = analysis['summary']
                        if isinstance(summary, dict) and 'overall_sentiment' in summary:
                            report += f"Overall Sentiment: {summary.get('overall_sentiment', 'unknown').upper()}\n"
                    
                    if 'risk_metrics' in analysis:
                        risk = analysis['risk_metrics']
                        if risk:
                            report += f"Risk Metrics:\n"
                            report += f"  • Volatility: {risk.get('volatility', 0):.2%}\n"
                            report += f"  • Sharpe Ratio: {risk.get('sharpe_ratio', 0):.2f}\n"
                            report += f"  • Max Drawdown: {risk.get('max_drawdown', 0):.2%}\n"
                    
                    report += "\n"
            
            return report
            
        except Exception as e:
            logger.error(f"Error generating market report: {e}")
            return f"Error generating report: {e}"
