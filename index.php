<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MetaTrader 5 Trading Interface</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            padding: 40px;
            max-width: 500px;
            width: 100%;
        }

        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 28px;
        }

        .trading-panel {
            display: flex;
            gap: 20px;
            margin-bottom: 30px;
        }

        .btn {
            flex: 1;
            padding: 20px;
            border: none;
            border-radius: 12px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .btn-buy {
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
            color: white;
        }

        .btn-buy:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(17, 153, 142, 0.4);
        }

        .btn-buy:active {
            transform: translateY(0);
        }

        .btn-sell {
            background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
            color: white;
        }

        .btn-sell:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(235, 51, 73, 0.4);
        }

        .btn-sell:active {
            transform: translateY(0);
        }

        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }

        .status {
            padding: 15px;
            border-radius: 8px;
            margin-top: 20px;
            text-align: center;
            font-weight: 500;
            display: none;
        }

        .status.success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
            display: block;
        }

        .status.error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
            display: block;
        }

        .status.loading {
            background: #d1ecf1;
            color: #0c5460;
            border: 1px solid #bee5eb;
            display: block;
        }

        .trading-info {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 12px;
            margin-top: 20px;
        }

        .trading-info h3 {
            color: #333;
            margin-bottom: 15px;
            font-size: 18px;
        }

        .info-item {
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid #dee2e6;
        }

        .info-item:last-child {
            border-bottom: none;
        }

        .info-label {
            color: #6c757d;
            font-weight: 500;
        }

        .info-value {
            color: #333;
            font-weight: 600;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>MetaTrader 5 Trading</h1>
        
        <div class="trading-panel">
            <button class="btn btn-buy" id="buyBtn" onclick="executeTrade('buy')">
                Buy
            </button>
            <button class="btn btn-sell" id="sellBtn" onclick="executeTrade('sell')">
                Sell
            </button>
        </div>

        <div id="status" class="status"></div>

        <div class="trading-info">
            <h3>Trading Information</h3>
            <div class="info-item">
                <span class="info-label">Symbol:</span>
                <span class="info-value" id="symbol">XAUUSD</span>
            </div>
            <div class="info-item">
                <span class="info-label">Lot Size:</span>
                <span class="info-value" id="lotSize">0.01</span>
            </div>
            <div class="info-item">
                <span class="info-label">Last Action:</span>
                <span class="info-value" id="lastAction">-</span>
            </div>
        </div>
    </div>

    <script>
        function executeTrade(action) {
            const buyBtn = document.getElementById('buyBtn');
            const sellBtn = document.getElementById('sellBtn');
            const status = document.getElementById('status');
            const lastAction = document.getElementById('lastAction');

            // Disable buttons during execution
            buyBtn.disabled = true;
            sellBtn.disabled = true;

            // Show loading status
            status.className = 'status loading';
            status.textContent = `Executing ${action.toUpperCase()} order...`;
            status.style.display = 'block';

            // Make AJAX request to PHP script
            fetch('execute_trade.php', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: `action=${action}`
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    status.className = 'status success';
                    status.textContent = data.message || `${action.toUpperCase()} order executed successfully!`;
                    lastAction.textContent = `${action.toUpperCase()} - ${new Date().toLocaleTimeString()}`;
                } else {
                    status.className = 'status error';
                    status.textContent = data.message || `Error executing ${action.toUpperCase()} order`;
                }
            })
            .catch(error => {
                status.className = 'status error';
                status.textContent = `Error: ${error.message}`;
            })
            .finally(() => {
                // Re-enable buttons
                buyBtn.disabled = false;
                sellBtn.disabled = false;
            });
        }
    </script>
</body>
</html>

