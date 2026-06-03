# Binance Futures Testnet Trading Bot

## Features
- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Input validation
- Logging support
- Error handling
- Binance Futures Testnet integration

## Setup

1. Create virtual environment

python -m venv venv

2. Activate environment

venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Add API credentials in .env

API_KEY=your_api_key
API_SECRET=your_api_secret

## Run

python bot.py

## Example Orders

MARKET:
BTCUSDT BUY 0.001

LIMIT:
BTCUSDT BUY 0.001 65000

## Assumptions

- Binance Futures Testnet account is active
- API permissions are enabled
- Internet connection is available