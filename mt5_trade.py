#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MetaTrader 5 Trading Script
This script connects to MetaTrader 5 and executes buy/sell orders
"""

import sys
import io
import json
import MetaTrader5 as mt5
from datetime import datetime

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Configuration
SYMBOL = "XAUUSD"  # Trading symbol (Gold)
LOT_SIZE = 0.01    # Change to your desired lot size
DEVIATION = 20     # Maximum price deviation in points
MAGIC_NUMBER = 123456  # Magic number for order identification

# MetaTrader 5 Account Credentials (Updated to match working app.py)
ACCOUNT_NUMBER = 98895387
PASSWORD = "1uBwDuU*"
SERVER = "MetaQuotes-Demo"

def initialize_mt5():
    """Initialize connection to MetaTrader 5 - Using exact method from working app.py"""
    # Method 1: Try initializing with login credentials directly (like working app.py)
    if mt5.initialize(login=ACCOUNT_NUMBER, password=PASSWORD, server=SERVER):
        # Success with credentials
        pass
    else:
        # Method 2: Try initializing without credentials first
        if mt5.initialize():
            # Now try to login
            if not mt5.login(login=ACCOUNT_NUMBER, password=PASSWORD, server=SERVER):
                error_code = mt5.last_error()
                mt5.shutdown()
                return False, f"MT5 login failed. Error: {error_code}. Please check account credentials."
        else:
            # Both methods failed
            error_code = mt5.last_error()
            error_msg = f"MetaTrader 5 initialization failed: {error_code}"
            
            # Provide specific guidance for common errors
            if error_code[0] == -6:
                error_msg += ". MT5 terminal must be running. Please open MetaTrader 5 terminal first."
            elif error_code[0] == -1:
                error_msg += ". MetaTrader 5 not found. Please install MT5 from https://www.metatrader5.com/"
            elif error_code[0] == -10005:
                error_msg += ". IPC timeout - MT5 terminal may not be running or is not responding. Please: 1) Open MetaTrader 5 terminal, 2) Wait for it to fully load, 3) Try again"
            
            return False, error_msg
    
    # Verify connection
    account_info = mt5.account_info()
    if account_info is None:
        mt5.shutdown()
        return False, "Failed to retrieve account information after login"
    
    # Verify we're connected to the correct account
    if account_info.login != ACCOUNT_NUMBER:
        mt5.shutdown()
        return False, f"Connected to different account ({account_info.login}). Expected account {ACCOUNT_NUMBER}."
    
    # Check if trading is enabled
    if not account_info.trade_allowed:
        mt5.shutdown()
        return False, f"Trading is disabled on account {account_info.login}. Please enable in MT5: Tools → Options → Trade tab → Check 'Allow live trading'"
    
    if not account_info.trade_expert:
        mt5.shutdown()
        return False, f"Expert trading is disabled on account {account_info.login}. Please enable in MT5: Tools → Options → Expert Advisors tab → Check 'Allow algorithmic trading'"
    
    return True, f"MetaTrader 5 initialized successfully. Connected to account {account_info.login}"

def get_account_info():
    """Get account information"""
    account_info = mt5.account_info()
    if account_info is None:
        return None
    return {
        'balance': account_info.balance,
        'equity': account_info.equity,
        'margin': account_info.margin,
        'free_margin': account_info.margin_free,
        'margin_level': account_info.margin_level,
        'currency': account_info.currency,
        'server': account_info.server,
        'login': account_info.login
    }

def get_symbol_info(symbol):
    """Get symbol information"""
    symbol_info = mt5.symbol_info(symbol)
    if symbol_info is None:
        return None
    return symbol_info

def place_order(action, symbol, lot, order_type):
    """Place a market order"""
    # Get symbol info
    symbol_info = mt5.symbol_info(symbol)
    if symbol_info is None:
        return False, f"Symbol {symbol} not found"
    
    # Check if symbol is available for trading
    if not symbol_info.visible:
        if not mt5.symbol_select(symbol, True):
            return False, f"Failed to select symbol {symbol}"
    
    # Get current price
    if order_type == mt5.ORDER_TYPE_BUY:
        price = mt5.symbol_info_tick(symbol).ask
        point = mt5.symbol_info(symbol).point
        sl = price - 100 * point  # Stop loss 100 points below
        tp = price + 100 * point  # Take profit 100 points above
    else:  # SELL
        price = mt5.symbol_info_tick(symbol).bid
        point = mt5.symbol_info(symbol).point
        sl = price + 100 * point  # Stop loss 100 points above
        tp = price - 100 * point  # Take profit 100 points below
    
    # Prepare request
    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": lot,
        "type": order_type,
        "price": price,
        "sl": sl,
        "tp": tp,
        "deviation": DEVIATION,
        "magic": MAGIC_NUMBER,
        "comment": f"Python {action} order",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }
    
    # Send order
    result = mt5.order_send(request)
    
    if result.retcode != mt5.TRADE_RETCODE_DONE:
        error_msg = f"Order failed: {result.retcode} - {result.comment}"
        # Provide helpful messages for common errors
        if result.retcode == 10027:
            error_msg += ". Please enable AutoTrading in MT5 terminal: Click the 'AutoTrading' button in MT5 toolbar (should turn GREEN)"
        elif result.retcode == 10017:
            error_msg += ". Trading is disabled on this account. Please check: 1) Account allows trading, 2) Enable trading in MT5: Tools → Options → Trade tab → Check 'Allow live trading', 3) Verify account is not restricted"
        elif result.retcode == 10004:
            error_msg += ". Requote error - price changed. This is normal, try again."
        elif result.retcode == 10006:
            error_msg += ". Request rejected. Check account balance and margin requirements."
        return False, error_msg
    
    return True, {
        "order_ticket": result.order,
        "volume": result.volume,
        "price": result.price,
        "bid": result.bid,
        "ask": result.ask,
        "comment": result.comment,
        "request_id": result.request_id,
        "retcode": result.retcode
    }

def main():
    """Main function"""
    if len(sys.argv) < 2:
        print(json.dumps({
            'success': False,
            'message': 'Usage: python mt5_trade.py <buy|sell>'
        }))
        sys.exit(1)
    
    action = sys.argv[1].lower()
    
    if action not in ['buy', 'sell']:
        print(json.dumps({
            'success': False,
            'message': 'Invalid action. Must be "buy" or "sell".'
        }))
        sys.exit(1)
    
    # Initialize MT5
    success, message = initialize_mt5()
    if not success:
        print(json.dumps({
            'success': False,
            'message': message
        }))
        sys.exit(1)
    
    try:
        # Get account info
        account_info = get_account_info()
        
        # Determine order type
        order_type = mt5.ORDER_TYPE_BUY if action == 'buy' else mt5.ORDER_TYPE_SELL
        
        # Place order
        success, result = place_order(action, SYMBOL, LOT_SIZE, order_type)
        
        if success:
            print(json.dumps({
                'success': True,
                'message': f'{action.upper()} order placed successfully',
                'symbol': SYMBOL,
                'lot_size': LOT_SIZE,
                'order_details': result,
                'account_info': account_info,
                'timestamp': datetime.now().isoformat()
            }))
        else:
            print(json.dumps({
                'success': False,
                'message': result
            }))
            sys.exit(1)
    
    except Exception as e:
        print(json.dumps({
            'success': False,
            'message': f'Error: {str(e)}'
        }))
        sys.exit(1)
    
    finally:
        # Shutdown MT5 connection
        mt5.shutdown()

if __name__ == '__main__':
    main()

