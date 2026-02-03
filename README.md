
# Binance Futures Testnet Trading Bot (Python)

A Python-based CLI application that places Market and Limit orders on Binance Futures Testnet (USDT-M) with proper input validation, logging, and error handling.

- This project demonstrates:
- Real-world exchange API interaction
- Clean backend structure
- Robust logging & exception handling
- CLI-based user interaction


## Acknowledgements

 - Binance for providing the Futures Testnet

- python-binance library maintainers

- Open-source Python community


## Documentation

| File                    | Purpose                                |
| ----------------------- | -------------------------------------- |
| `cli.py`                | CLI entry point for placing orders     |
| `bot/client.py`         | Binance Futures Testnet client wrapper |
| `bot/orders.py`         | Market & Limit order placement logic   |
| `bot/validators.py`     | Input validation logic                 |
| `bot/logging_config.py` | Centralized logging configuration      |
| `logs/bot.log`          | API request, response & error logs     |

## Concepts Used

- Binance Futures API (USDT-M)
- CLI argument parsing (argparse)
- API request signing & timestamp sync
- Structured logging
- Exception handling
- Modular Python project design

## Project Structure

High-level directory layout of the trading bot application:

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
└── logs/
    └── bot.log
```


## Run Locally

Clone the project

```bash
git clone https://github.com/<rudrava12>/trading-bot-binance-testnet.git
```

Go to the project directory:

```bash
cd trading_bot
```

Create virtual environment (optional but recommended):

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```
Environment Setup:

1. Create a Binance Futures Testnet account
2. Generate API Key & Secret
3. Add keys inside `cli.py`:
```bash
API_KEY = "PUT_TESTNET_API_KEY"
API_SECRET = "PUT_TESTNET_SECRET_KEY"
```
## Usage/Examples


### 📌 Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### 📌 Limit Order (SELL above market price)

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 75000
```

### 📌 Limit Order (BUY below market price)

```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 65000
```

### Output Example

```
Order Request Summary
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.01, 'price': None}

Order Successful
Order ID: 12098742914
Status: NEW
Executed Qty: 0.000
Avg Price: 0.00
```
## Logging

All API interactions are logged to:

```
logs/bot.log
```

Logs include:

- API request details
- API responses
- Validation errors
- Exchange-side errors (e.g. invalid price, timestamp issues)
## Features

- Market & Limit order support
- BUY & SELL order sides
- Binance Futures Testnet (USDT-M)
- CLI-based interaction
- Input validation
- Timestamp synchronization
- Structured logging
- Clean modular codebase


## Assumptions

- Testnet environment only
- USDT-M Futures contracts
- No leverage or margin configuration
- Order status may remain `NEW` on testnet
## Limitations

- No strategy logic (execution-only bot)
- No position management
- No leverage control
- No real funds involved
## Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Open a pull request

    Please ensure:
- Code is clean and readable
- Logs remain meaningful
- No secrets are committed


## License

This project is intended for educational and evaluation purposes only.


## Author

- [@rudrava12](https://www.github.com/rudrava12)

