<?php
/**
 * Configuration file for MetaTrader 5 Trading Interface
 */

// Python executable path (adjust if Python is not in PATH)
// Windows example: 'C:\\Python39\\python.exe'
// Linux/Mac example: '/usr/bin/python3' or '/usr/local/bin/python3'
define('PYTHON_PATH', 'python'); // Use 'python' if in PATH, or full path

// Python script path
define('PYTHON_SCRIPT', __DIR__ . '/mt5_trade.py');

// Trading configuration (can be overridden in Python script)
define('DEFAULT_SYMBOL', 'XAUUSD');
define('DEFAULT_LOT_SIZE', 0.01);

// Logging
define('LOG_ENABLED', true);
define('LOG_FILE', __DIR__ . '/logs/trading.log');

// Create logs directory if it doesn't exist
if (LOG_ENABLED && !is_dir(__DIR__ . '/logs')) {
    mkdir(__DIR__ . '/logs', 0755, true);
}
?>

