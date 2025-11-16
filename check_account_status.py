#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MetaTrader 5 Account Status Checker
This script checks the current account status and trading permissions
"""

import sys
import io
import json
import MetaTrader5 as mt5

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Configuration
ACCOUNT_NUMBER = 98895387
PASSWORD = "1uBwDuU*"
SERVER = "MetaQuotes-Demo"

def check_account_status():
    """Check account status and trading permissions"""
    
    # Initialize MT5
    if not mt5.initialize(login=ACCOUNT_NUMBER, password=PASSWORD, server=SERVER):
        if not mt5.initialize():
            error_code = mt5.last_error()
            print(json.dumps({
                'success': False,
                'error': 'MT5 initialization failed',
                'error_code': str(error_code)
            }, indent=2))
            return
        
        if not mt5.login(login=ACCOUNT_NUMBER, password=PASSWORD, server=SERVER):
            error_code = mt5.last_error()
            print(json.dumps({
                'success': False,
                'error': 'MT5 login failed',
                'error_code': str(error_code)
            }, indent=2))
            mt5.shutdown()
            return
    
    # Get account info
    account_info = mt5.account_info()
    if account_info is None:
        print(json.dumps({
            'success': False,
            'error': 'Failed to retrieve account information'
        }, indent=2))
        mt5.shutdown()
        return
    
    # Check all relevant properties
    status = {
        'success': True,
        'account_info': {
            'login': account_info.login,
            'server': account_info.server,
            'balance': account_info.balance,
            'equity': account_info.equity,
            'currency': account_info.currency,
        },
        'trading_permissions': {
            'trade_allowed': account_info.trade_allowed,
            'trade_expert': account_info.trade_expert,
            'tradeapi_disabled': getattr(account_info, 'tradeapi_disabled', 'N/A'),
        },
        'account_properties': {
            'margin_so_mode': account_info.margin_so_mode,
            'margin_so_call': account_info.margin_so_call,
            'margin_so_so': account_info.margin_so_so,
        },
        'status': {
            'connected': account_info.login == ACCOUNT_NUMBER,
            'trading_enabled': account_info.trade_allowed,
            'expert_trading_enabled': account_info.trade_expert,
        },
        'recommendations': []
    }
    
    # Add recommendations based on status
    if not account_info.trade_allowed:
        status['recommendations'].append({
            'issue': 'Trading is disabled',
            'solution': 'Enable "Allow live trading" in MT5: Tools → Options → Trade tab',
            'note': 'This option might be at the bottom of the Trade tab - try scrolling down'
        })
    
    if not account_info.trade_expert:
        status['recommendations'].append({
            'issue': 'Expert/Algorithmic trading is disabled',
            'solution': 'Enable "Allow algorithmic trading" in MT5: Tools → Options → Expert Advisors tab',
            'note': 'You already have this enabled based on your screenshot'
        })
    
    if account_info.trade_allowed and account_info.trade_expert:
        status['recommendations'].append({
            'issue': 'All settings correct!',
            'solution': 'Make sure AutoTrading button is GREEN in MT5 toolbar',
            'note': 'If AutoTrading button is not green, click it to enable'
        })
    
    print(json.dumps(status, indent=2))
    
    # Also print a summary
    print("\n" + "="*60)
    print("SUMMARY:")
    print("="*60)
    print(f"Account: {account_info.login}")
    print(f"Server: {account_info.server}")
    print(f"Trade Allowed: {'✅ YES' if account_info.trade_allowed else '❌ NO'}")
    print(f"Expert Trading: {'✅ YES' if account_info.trade_expert else '❌ NO'}")
    print("="*60)
    
    if not account_info.trade_allowed:
        print("\n⚠️  ISSUE: Trading is disabled!")
        print("   → Go to MT5: Tools → Options → Trade tab")
        print("   → Look for 'Allow live trading' checkbox")
        print("   → If you don't see it, try scrolling down in the Trade tab")
        print("   → Or check if it's in the Server tab")
    
    if not account_info.trade_expert:
        print("\n⚠️  ISSUE: Expert trading is disabled!")
        print("   → Go to MT5: Tools → Options → Expert Advisors tab")
        print("   → Check 'Allow algorithmic trading'")
    
    if account_info.trade_allowed and account_info.trade_expert:
        print("\n✅ All trading permissions are enabled!")
        print("   → Make sure AutoTrading button is GREEN in MT5 toolbar")
    
    mt5.shutdown()

if __name__ == '__main__':
    check_account_status()



