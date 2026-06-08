# Binance Futures Testnet Trading Bot

## 1. Project Overview

This project is a Command Line Interface (CLI) application that places trades on the Binance Futures Testnet (USDT-M). It is built using Python 3 and the `python-binance` library. The application supports placing MARKET and LIMIT orders for both BUY and SELL sides.

It features robust error handling, input validation, and centralized logging to ensure production-grade reliability while interacting with the exchange.

## 2. Features

- **Order Types**: Place MARKET and LIMIT orders on the USDT-M futures testnet.
- **Direction**: Supports BUY and SELL orders.
- **Mock/Simulation Fallback Mode**: If valid API credentials are not set in the `.env` file (e.g. keeping the default placeholders), the bot automatically runs in a local **Mock Mode**. This allows you to run, test, and preview order executions without needing to sign up or authenticate with Binance.
- **CLI Interface**: Uses `argparse` for a clean terminal experience.
- **Bonus Feature: Interactive Prompts**: If any required arguments are missing from the CLI command, the script will interactively prompt the user for them.
- **Validation**: Strict validation of symbols, sides, order types, quantities, and prices to prevent invalid requests.
- **Error Handling**: Graceful error handling that catches Binance API errors, network issues, and validation failures without exposing stack traces to the user.
- **Logging**: Centralized, rotating file logging (max 5MB, up to 3 backups) capturing requests, responses, and errors.


## 3. Folder Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py          # Package initializer
│   ├── client.py            # Binance API client wrapper
│   ├── orders.py            # Business logic and coordination
│   ├── validators.py        # Input validation rules
│   ├── exceptions.py        # Custom exceptions
│   └── logging_config.py    # Centralized logger setup
│
├── logs/                    # Directory for log files (generated automatically)
│   ├── trading_bot.log
│   ├── sample_market_order.log
│   └── sample_limit_order.log
│
├── .env.example             # Template for environment variables
├── cli.py                   # Main CLI entrypoint
├── README.md                # Project documentation
├── requirements.txt         # Python dependencies
└── .gitignore               # Git ignore rules
```

## 4. Installation

```bash
# Clone the repository (if applicable)
git clone <repo>
cd trading_bot

# Create and activate a virtual environment
python -m venv venv
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 5. Environment Setup

Create a `.env` file in the root directory and add your Binance Testnet API credentials:

```bash
# Copy the example file
cp .env.example .env

# Edit the .env file with your credentials
API_KEY=your_api_key_here
API_SECRET=your_api_secret_here
```

*Note: You can get testnet credentials from https://testnet.binancefuture.com/*

#### Out-of-the-box Testing (Mock Mode)
If you do not have Binance API keys or do not wish to go through the Binance signup process, **you can leave the placeholder credentials as they are**. The application will automatically detect the default values and fall back to a local **Mock/Simulation mode** that behaves exactly like the live environment.


## 6. Usage Examples

### Market Buy
Place a MARKET buy order for 0.001 BTCUSDT.

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Sell
Place a LIMIT sell order for 0.001 BTCUSDT at a price of 70000.

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

### Interactive Mode (Bonus Feature)
Simply run the script without arguments or with partial arguments to be prompted for the rest:

```bash
python cli.py
```
Output:
```
Enter Symbol: BTCUSDT
Enter Side: BUY
Enter Order Type: MARKET
Enter Quantity: 0.001
```

## 7. Logging Explanation

The bot utilizes Python's built-in `logging` library configured via a `RotatingFileHandler`. 
- **Location**: Logs are saved to `logs/trading_bot.log`.
- **Format**: `YYYY-MM-DD HH:MM:SS | LEVEL | module | action | details`
- **Rotation**: The log file is limited to 5 MB. Once it reaches this size, it rolls over. Up to 3 backup logs are kept.
- **Content**: Contains timestamps, order request payloads, order response payloads from Binance, and detailed error information for debugging.

## 8. Assumptions

- The user has created an account on the Binance Futures Testnet and generated valid API keys.
- The environment has Python 3.7+ installed.
- The user has sufficient testnet funds (USDT) to place the requested orders.
- Only the `USDT-M` (Coin-Margined is not supported) futures market is targeted.

## 9. Error Handling Overview

The application is designed to never show raw stack traces to the end-user. Errors are categorized as follows:
- **Validation Errors**: Raised locally before hitting the network (e.g., negative quantity). Handled and displayed as a clear validation message.
- **Binance API Errors**: Raised when Binance rejects the request (e.g., invalid symbol, insufficient margin). The status code and Binance message are parsed, logged, and a user-friendly error is shown.
- **Network/Timeout Errors**: Raised when the internet connection drops or Binance is unreachable. Logged and reported as network failures.
- **Unexpected Exceptions**: A broad catch-all for anything else. The stack trace is logged in the `logs/` directory, while a generic "Unexpected error" message is shown to the user.
