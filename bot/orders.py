from bot.logging_config import logger

def place_market_order(client, symbol, side, quantity):
    try:
        logger.info(f"Placing MARKET order: {symbol}, {side}, {quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity,
            recvWindow=5000
        )

        logger.info(f"Market order response: {order}")
        return order

    except Exception as e:
        logger.error(f"Market order failed: {e}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    try:
        logger.info(
            f"Placing LIMIT order: {symbol}, {side}, {quantity}, price={price}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC",
            recvWindow=5000
        )

        logger.info(f"Limit order response: {order}")
        return order

    except Exception as e:
        logger.error(f"Limit order failed: {e}")
        raise
