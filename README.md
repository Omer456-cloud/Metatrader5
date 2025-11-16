# MetaTrader 5 Trading Interface

Simple web-based trading interface to execute Buy/Sell orders on MetaTrader 5.

## Quick Start

### 1. Install Dependencies
```bash
pip install MetaTrader5
```

### 2. Configure Account (if needed)
Edit `mt5_trade.py`:
```python
ACCOUNT_NUMBER = 98895387
PASSWORD = "1uBwDuU*"
SERVER = "MetaQuotes-Demo"
SYMBOL = "XAUUSD"
```

### 3. Start Web Server

**Using XAMPP:**
1. Start Apache in XAMPP Control Panel
2. Access: `http://localhost/ZeeshanBhai/index.php`

**Using PHP Built-in Server:**
```bash
php -S localhost:8000
```
Then access: `http://localhost:8000/index.php`

### 4. Enable AutoTrading in MT5
- Open MetaTrader 5 terminal
- Click "AutoTrading" button (should turn GREEN)
- Keep MT5 terminal running

### 5. Start Trading
- Open the web interface in browser
- Click **Buy** or **Sell** to execute trades

## Project Structure

```
.
├── index.php          # Web interface (Buy/Sell buttons)
├── execute_trade.php  # PHP backend
├── mt5_trade.py      # Python MT5 integration
├── config.php        # Configuration
└── requirements.txt  # Python dependencies
```

## Important Notes

- **MetaTrader 5 terminal must be running** (but doesn't need to be logged in - script handles login)
- **AutoTrading must be enabled** in MT5 terminal
- Test with demo account first
- Keep MT5 terminal open while trading

## Troubleshooting

**"AutoTrading disabled by client"**
- Enable AutoTrading button in MT5 terminal (should be GREEN)

**"Initialization failed"**
- Ensure MT5 is installed
- MT5 terminal should be running (can be closed, script will connect)
