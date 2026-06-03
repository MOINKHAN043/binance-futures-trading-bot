from bot.client import get_client
from bot.logging_config import logger

client = get_client()

def market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"Market Order Success: {order}")
        return order

    except Exception as e:
        logger.error(f"Market Order Error: {str(e)}")
        raise 
def limit_order(symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )

        logger.info(f"Limit Order Success: {order}")
        return order

    except Exception as e:
        logger.error(f"Limit Order Error: {str(e)}")
        raise    